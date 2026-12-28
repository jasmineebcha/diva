"""Automated system and acceptance tests for DIVA."""

from pathlib import Path

import pytest
import streamlit as st
from streamlit.testing.v1 import AppTest

import database
import assessment
import assessment_framework
import question_bank

from demo_scenario import (
    DEMO_ORGANIZATION,
    DEMO_SERVICE,
    get_demo_responses
)


APP_PATH = Path(__file__).resolve().parents[1] / "src" / "app.py"

SUBMIT_KEY = (
    "FormSubmitter:diva_assessment_form-Complete assessment"
)


@pytest.fixture
def system_app(tmp_path, monkeypatch):
    """Run the integrated application with an isolated database."""

    db_path = tmp_path / "system_test.db"

    def test_connection():
        return database.get_connection(db_path)

    def test_initialize():
        database.initialize_database(db_path)

    monkeypatch.setattr(
        assessment, "get_connection", test_connection
    )
    monkeypatch.setattr(
        assessment, "initialize_database", test_initialize
    )
    monkeypatch.setattr(
        assessment_framework, "get_connection", test_connection
    )
    monkeypatch.setattr(
        question_bank, "get_connection", test_connection
    )

    st.cache_resource.clear()

    app = AppTest.from_file(
        str(APP_PATH), default_timeout=30
    ).run()

    yield app

    st.cache_resource.clear()


def open_assessment(app):
    app.radio(key="navigation").set_value(
        "New assessment"
    ).run()


def load_demo(app):
    open_assessment(app)
    app.button[0].click().run()


def submit_demo(app):
    load_demo(app)
    app.checkbox(
        key="assessment_form_disclosure"
    ).set_value(True)
    app.button(key=SUBMIT_KEY).click().run()


def test_st01_application_startup(system_app):
    assert len(system_app.exception) == 0
    assert system_app.title[0].value == (
        "Digital Inclusion & Visibility Assessment"
    )


def test_st02_complete_assessment_form(system_app):
    open_assessment(system_app)

    assert len(system_app.exception) == 0
    assert len(system_app.radio) == 37
    assert len(system_app.text_area) == 36
    assert len(system_app.text_input) == 2
    assert len(system_app.checkbox) == 1


def test_st03_empty_assessment_rejected(system_app):
    open_assessment(system_app)

    system_app.button(key=SUBMIT_KEY).click().run()

    assert len(system_app.exception) == 0
    assert len(system_app.error) > 0
    assert assessment.list_assessments() == []


def test_st04_missing_disclosure_rejected(system_app):
    load_demo(system_app)

    assert not system_app.checkbox(
        key="assessment_form_disclosure"
    ).value

    system_app.button(key=SUBMIT_KEY).click().run()

    assert len(system_app.exception) == 0
    assert len(system_app.error) > 0
    assert assessment.list_assessments() == []


def test_st05_complete_assessment_workflow(system_app):
    submit_demo(system_app)

    assert len(system_app.exception) == 0
    assert system_app.radio(
        key="navigation"
    ).value == "Assessment results"

    records = assessment.list_assessments()
    assert len(records) == 1

    assessment_id = records[0]["assessment_id"]

    assert system_app.selectbox(
        key="selected_result_id"
    ).value == assessment_id

    result = assessment.get_assessment(assessment_id)

    assert result["assessment"]["organization_name"] == (
        DEMO_ORGANIZATION
    )
    assert result["assessment"]["service_name"] == DEMO_SERVICE

    assert len(result["responses"]) == 36
    assert len(result["dimension_results"]) == 6
    assert len(result["recommendations"]) == 26

    expected = get_demo_responses()

    for response in result["responses"]:
        original = expected[response["question_id"]]
        assert response["response_value"] == original["response_value"]
        assert response["evidence"] == original.get("evidence", "").strip()


def test_st06_saved_results_retrieval(system_app):
    submit_demo(system_app)

    assessment_id = assessment.list_assessments()[0]["assessment_id"]

    fresh_app = AppTest.from_file(
        str(APP_PATH), default_timeout=30
    ).run()

    fresh_app.radio(key="navigation").set_value(
        "Assessment results"
    ).run()

    assert len(fresh_app.exception) == 0
    assert fresh_app.selectbox(
        key="selected_result_id"
    ).value == assessment_id

    assert len(assessment.list_assessments()) == 1
