from assessment import (
    MAX_ORGANIZATION_LENGTH,
    MAX_SERVICE_LENGTH,
    MAX_EVIDENCE_LENGTH
)



import streamlit as st
import pandas as pd
import altair as alt

from assessment import (
    initialize_system,
    submit_assessment,
    get_assessment,
    list_assessments
)

from question_bank import get_questions
from scoring import RESPONSE_SCORES

from demo_scenario import (
    DEMO_ORGANIZATION,
    DEMO_SERVICE,
    get_demo_responses
)

from assessment_framework import (
    FRAMEWORK_VERSION,
    get_dimensions
)


st.set_page_config(
    page_title="DIVA | Digital Inclusion & Visibility Assessment",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="expanded"
)


@st.cache_resource
def setup_system():
    """Initialize the application database."""

    initialize_system()
    return True


setup_system()


DIMENSION_ICONS = {
    1: "♿",
    2: "🌐",
    3: "📚",
    4: "🤝",
    5: "🔒",
    6: "🏛️"
}


def show_home():
    """Display the DIVA introduction and assessment overview."""

    st.title("Digital Inclusion & Visibility Assessment")

    st.subheader(
        "Understand your digital inclusion practices"
    )

    st.write(
        "DIVA helps organizations identify barriers to "
        "digital participation and explore opportunities "
        "to make their digital services more inclusive."
    )

    st.write(
        "The assessment examines organizational practices "
        "across six interconnected dimensions of digital "
        "inclusion."
    )

    st.divider()

    st.header("Assessment dimensions")

    dimensions = get_dimensions()

    for start in range(0, len(dimensions), 2):

        columns = st.columns(2)

        for column, dimension in zip(
            columns,
            dimensions[start:start + 2]
        ):

            dimension_id = dimension["dimension_id"]

            with column:

                with st.container(border=True):

                    st.markdown(
                        f"### {DIMENSION_ICONS[dimension_id]} "
                        f"{dimension['name']}"
                    )

                    st.write(dimension["description"])

                    st.caption("6 assessment questions")

    st.divider()

    st.header("How DIVA works")

    st.markdown(
        """
        1. Identify the organization and digital service
           being assessed.
        2. Evaluate practices across all 36 assessment
           questions.
        3. Provide supporting evidence or explanations.
        4. Review dimension scores and assessment coverage.
        5. Explore recommendations for improvement and
           further investigation.
        """
    )

    st.header("Assessment methodology")

    score_column, coverage_column = st.columns(2)

    with score_column:

        with st.container(border=True):

            st.subheader("Dimension score")

            st.write(
                "Reflects the level of implementation "
                "among questions that can be scored."
            )

            st.latex(
                r"\frac{\text{Earned points}}"
                r"{\text{Maximum scored points}}"
                r"\times 100"
            )

    with coverage_column:

        with st.container(border=True):

            st.subheader("Assessment coverage")

            st.write(
                "Reflects how much of the applicable "
                "assessment could be evaluated."
            )

            st.latex(
                r"\frac{\text{Scored questions}}"
                r"{\text{Applicable questions}}"
                r"\times 100"
            )

    st.info(
        "A high dimension score does not necessarily "
        "indicate comprehensive inclusion. Scores should "
        "always be interpreted alongside assessment "
        "coverage and supporting evidence."
    )

    st.divider()

    st.header("Prototype disclosure")

    st.warning(
        "DIVA is a preliminary research prototype. "
        "Its assessment framework has not been formally "
        "validated. Results do not constitute legal "
        "compliance verification, accessibility "
        "certification or an independent audit."
    )

    st.write(
        "This prototype is intended for demonstration "
        "using fictional organizational scenarios. "
        "Do not enter personal, confidential or "
        "sensitive information."
    )


def load_demo_scenario():
    """Populate the form with fictional demonstration data."""

    st.session_state["assessment_form_organization"] = (
        DEMO_ORGANIZATION
    )

    st.session_state["assessment_form_service"] = (
        DEMO_SERVICE
    )

    st.session_state["assessment_form_disclosure"] = False

    for question_id, response in get_demo_responses().items():

        st.session_state[
            f"assessment_form_response_{question_id}"
        ] = response["response_value"]

        st.session_state[
            f"assessment_form_evidence_{question_id}"
        ] = response["evidence"]

    st.session_state["demo_loaded"] = True




def show_assessment():
    """Display and process the DIVA assessment form."""

    st.title("New assessment")

    st.write(
        "Evaluate a specific digital service across "
        "the six dimensions of digital inclusion."
    )

    st.warning(
        "This is a research prototype. Use fictional "
        "organizational information only. Do not enter "
        "personal, confidential or sensitive information."
    )

    if "assessment_submitted" not in st.session_state:
        st.session_state.assessment_submitted = None

    if st.session_state.assessment_submitted is not None:

        st.success(
            "Assessment completed and saved successfully."
        )

        st.write(
            f"Assessment ID: "
            f"{st.session_state.assessment_submitted}"
        )

        st.info(
            "Select Assessment results in the sidebar "
            "to review your scores and recommendations."
        )

        if st.button("Start another assessment"):

            for key in list(st.session_state.keys()):
                if key.startswith("assessment_form_"):
                    del st.session_state[key]

            st.session_state.assessment_submitted = None
            st.session_state.demo_loaded = False
            st.rerun()

        return


    with st.expander("Demonstration mode"):

        st.write(
            "Load a fictional nonprofit scenario to explore "
            "DIVA's assessment and recommendation features."
        )

        st.caption(
            "Loading this scenario replaces existing form "
            "responses. All demonstration data is fictional."
        )

        st.button(
            "Load demonstration scenario",
            on_click=load_demo_scenario
        )

    if st.session_state.get("demo_loaded", False):

        st.info(
            "Fictional BridgePoint demonstration data loaded. "
            "Review or modify the responses before submitting."
        )



    with st.form("diva_assessment_form"):

        st.header("1. Assessment information")

        organization_name = st.text_input(
            "Organization name",
            placeholder="Enter a fictional organization name",
            max_chars=MAX_ORGANIZATION_LENGTH,
            key="assessment_form_organization"
        )

        service_name = st.text_input(
            "Digital service being assessed",
            placeholder="e.g. Online program registration",
            max_chars=MAX_SERVICE_LENGTH,
            key="assessment_form_service"
        )

        st.subheader("Prototype acknowledgement")

        st.write(
            "DIVA provides a preliminary self-assessment "
            "of digital inclusion practices. Findings are "
            "based on submitted responses and evidence. "
            "Results do not constitute formal certification, "
            "legal compliance verification or an independent audit."
        )

        disclosure_acknowledged = st.checkbox(
            "I understand the purpose and limitations "
            "of this assessment.",
            key="assessment_form_disclosure"
        )

        st.divider()

        st.header("2. Assessment questions")

        st.write(
            "Select the response that best reflects "
            "the organization's current practices."
        )

        with st.expander("Understanding the response options"):

            st.markdown(
                """
                - **Implemented (2 points):** The practice
                  is implemented.
                - **Partially implemented (1 point):**
                  The practice is implemented to some extent.
                - **Not implemented (0 points):**
                  The practice is not implemented.
                - **Unknown:** There is insufficient
                  information to evaluate the practice.
                - **Not applicable:** The practice does not
                  apply to the service being assessed.
                """
            )

            st.caption(
                "Unknown responses affect assessment coverage "
                "but are excluded from dimension scores. "
                "Not applicable responses are excluded from "
                "both calculations and require justification."
            )

        responses = {}

        for dimension in get_dimensions():

            dimension_id = dimension["dimension_id"]

            with st.expander(
                f"D{dimension_id:02d}: "
                f"{dimension['name']}",
                expanded=(dimension_id == 1)
            ):

                st.write(dimension["description"])

                questions = get_questions(dimension_id)

                for question in questions:

                    question_id = question["question_id"]

                    with st.container(border=True):

                        st.markdown(
                            f"### Q{question_id:02d}. "
                            f"{question['title']}"
                        )

                        st.write(question["question_text"])

                        st.caption(question["guidance"])

                        with st.expander(
                            f"Scoring guidance for Q{question_id:02d}"
                        ):

                            for option, criterion in (
                                question["scoring_criteria"].items()
                            ):

                                st.markdown(
                                    f"**{option}:** {criterion}"
                                )

                            st.markdown(
                                "**Not applicable:** "
                                + question["not_applicable_guidance"]
                            )

                            st.markdown("**Suggested evidence**")

                            st.write(
                                question["suggested_evidence"]
                            )

                            st.markdown("**Supporting sources**")

                            st.caption(
                                question["source_reference"]
                            )

                        response_value = st.radio(
                            f"Response for Q{question_id:02d}",
                            options=list(RESPONSE_SCORES.keys()),
                            index=None,
                            key=(
                                f"assessment_form_response_"
                                f"{question_id}"
                            )
                        )

                        evidence = st.text_area(
                            f"Evidence or justification "
                            f"for Q{question_id:02d}",
                            max_chars=MAX_EVIDENCE_LENGTH,
                            placeholder=(
                                "Describe supporting evidence, "
                                "observations or relevant context."
                            ),
                            help=(
                                "Required when selecting "
                                "Not applicable. Do not include "
                                "personal or sensitive information."
                            ),
                            key=(
                                f"assessment_form_evidence_"
                                f"{question_id}"
                            )
                        )

                        responses[question_id] = {
                            "response_value": response_value,
                            "evidence": evidence
                        }

        st.divider()

        st.header("3. Submit assessment")

        st.write(
            "Review your responses before submitting. "
            "All 36 questions require a response."
        )

        submitted = st.form_submit_button(
            "Complete assessment",
            type="primary"
        )

    if submitted:

        unanswered = [
            f"Q{question_id:02d}"
            for question_id, response in responses.items()
            if response["response_value"] is None
        ]

        if unanswered:

            st.error(
                "Please answer the following questions: "
                + ", ".join(unanswered)
            )

            return

        try:

            assessment_id = submit_assessment(
                organization_name=organization_name,
                service_name=service_name,
                disclosure_acknowledged=disclosure_acknowledged,
                responses=responses
            )

            st.session_state.assessment_submitted = assessment_id
            st.session_state["pending_navigation"] = "Assessment results"
            st.session_state["pending_result_id"] = assessment_id

            st.rerun()

        except ValueError as error:

            st.error(str(error))



def show_results():
    """Display saved assessment results and recommendations."""

    st.title("Assessment results")

    assessments = list_assessments()

    if not assessments:

        st.info(
            "No completed assessments are available. "
            "Complete a new assessment to view results."
        )

        return

    assessment_options = {
        item["assessment_id"]: (
            f"#{item['assessment_id']} | "
            f"{item['organization_name']} | "
            f"{item['service_name']}"
        )
        for item in assessments
    }

    pending_id = st.session_state.pop("pending_result_id", None)

    if pending_id in assessment_options:
        st.session_state["selected_result_id"] = pending_id
        st.success("Assessment completed and saved successfully.")

    assessment_id = st.selectbox(
        "Select a completed assessment",
        options=list(assessment_options.keys()),
        format_func=lambda value: assessment_options[value],
        key="selected_result_id"
    )

    result = get_assessment(assessment_id)

    assessment = result["assessment"]
    responses = result["responses"]
    dimension_results = result["dimension_results"]
    recommendations = result["recommendations"]

    questions = {
        question["question_id"]: question
        for question in get_questions()
    }

    dimensions = {
        dimension["dimension_id"]: dimension["name"]
        for dimension in get_dimensions()
    }

    st.divider()

    st.header("Assessment overview")

    with st.container(border=True):

        st.subheader(assessment["organization_name"])

        st.write(
            f"**Digital service:** "
            f"{assessment['service_name']}"
        )

        st.write(
            f"**Assessment ID:** "
            f"{assessment['assessment_id']}"
        )

        st.write(
            f"**Framework version:** "
            f"v{assessment['framework_version']}"
        )

        st.write(
            f"**Completed (UTC):** "
            f"{assessment['created_at']}"
        )

    barriers = sum(
        response["response_value"] == "Not implemented"
        for response in responses
    )

    improvements = sum(
        response["response_value"] == "Partially implemented"
        for response in responses
    )

    unknowns = sum(
        response["response_value"] == "Unknown"
        for response in responses
    )

    implemented = sum(
        response["response_value"] == "Implemented"
        for response in responses
    )

    not_applicable = sum(
        response["response_value"] == "Not applicable"
        for response in responses
    )

    scored = implemented + improvements + barriers

    applicable = len(responses) - not_applicable

    overall_coverage = (
        scored / applicable * 100
        if applicable > 0
        else None
    )

    columns = st.columns(4)

    columns[0].metric(
        "Identified barriers",
        barriers
    )

    columns[1].metric(
        "Improvement opportunities",
        improvements
    )

    columns[2].metric(
        "Further investigation",
        unknowns
    )

    columns[3].metric(
        "Assessment coverage",
        (
            f"{overall_coverage:.1f}%"
            if overall_coverage is not None
            else "N/A"
        )
    )

    st.divider()

    st.header("Dimension results")

    st.write(
        "Dimension scores reflect implementation among "
        "scored questions. Coverage indicates how much "
        "of the applicable assessment could be evaluated."
    )

    for dimension in dimension_results:

        dimension_id = dimension["dimension_id"]
        score = dimension["dimension_score"]
        coverage = dimension["coverage"]

        with st.container(border=True):

            st.markdown(
                f"### {DIMENSION_ICONS[dimension_id]} "
                f"{dimension['dimension_name']}"
            )

            score_column, coverage_column = st.columns(2)

            with score_column:

                st.metric(
                    "Dimension score",
                    (
                        f"{score:.1f}%"
                        if score is not None
                        else "N/A"
                    )
                )

                if score is not None:
                    st.progress(score / 100)
                else:
                    st.caption(
                        "Insufficient information to "
                        "calculate a score."
                    )

            with coverage_column:

                st.metric(
                    "Assessment coverage",
                    (
                        f"{coverage:.1f}%"
                        if coverage is not None
                        else "N/A"
                    )
                )

                if coverage is not None:
                    st.progress(coverage / 100)
                else:
                    st.caption(
                        "No applicable questions."
                    )

    st.subheader("Dimension comparison")

    chart_data = pd.DataFrame([
        {
            "Dimension": item["dimension_name"],
            "Dimension score": item["dimension_score"],
            "Assessment coverage": item["coverage"]
        }
        for item in dimension_results
    ])


    chart_long = chart_data.melt(
        id_vars=["Dimension"],
        var_name="Metric",
        value_name="Percentage"
    )

    dimension_order = [
        item["dimension_name"]
        for item in dimension_results
    ]

    metric_order = [
        "Dimension score",
        "Assessment coverage"
    ]

    chart = alt.Chart(chart_long).mark_bar(
        cornerRadiusEnd=4
    ).encode(
        x=alt.X(
            "Percentage:Q",
            title="Percentage (%)",
            scale=alt.Scale(domain=[0, 100]),
            axis=alt.Axis(
                values=[0, 20, 40, 60, 80, 100],
                labelExpr="datum.value + '%'"
            )
        ),
        y=alt.Y(
            "Dimension:N",
            sort=dimension_order,
            title=None,
            axis=alt.Axis(
                labelLimit=350,
                labelFontSize=12
            )
        ),
        yOffset=alt.YOffset(
            "Metric:N",
            sort=metric_order
        ),
        color=alt.Color(
            "Metric:N",
            scale=alt.Scale(
                domain=metric_order,
                range=["#8B3A78", "#64748B"]
            ),
            legend=alt.Legend(
                title=None,
                orient="bottom"
            )
        ),
        tooltip=[
            alt.Tooltip("Dimension:N"),
            alt.Tooltip("Metric:N"),
            alt.Tooltip(
                "Percentage:Q",
                format=".1f",
                title="Percentage (%)"
            )
        ]
    ).properties(
        height=360
    ).configure_view(
        stroke=None
    )

    st.altair_chart(
        chart,
        width="stretch"
    )


    st.caption(
        "Missing scores are not equivalent to zero. "
        "Refer to the individual dimension results "
        "when interpreting incomplete assessments."
    )

    st.divider()

    st.header("Findings and recommendations")

    st.write(
        "Recommendations are generated using predefined "
        "rules associated with individual assessment "
        "questions."
    )

    finding_groups = [
        (
            "Identified barrier",
            "Identified barriers",
            "Practices reported as not implemented."
        ),
        (
            "Improvement opportunity",
            "Improvement opportunities",
            "Practices reported as partially implemented."
        ),
        (
            "Further investigation required",
            "Further investigation required",
            "Practices that could not be evaluated "
            "with the available information."
        )
    ]

    for classification, heading, description in finding_groups:

        matching = [
            recommendation
            for recommendation in recommendations
            if recommendation["finding_classification"]
            == classification
        ]

        st.subheader(f"{heading} ({len(matching)})")

        st.caption(description)

        if not matching:

            st.write("No findings in this category.")

            continue

        for recommendation in matching:

            question_id = recommendation["question_id"]
            question = questions[question_id]

            with st.expander(
                f"Q{question_id:02d}: {question['title']}"
            ):

                st.caption(
                    dimensions[question["dimension_id"]]
                )

                st.write(question["question_text"])

                st.markdown("**Finding**")

                st.write(
                    recommendation["finding_classification"]
                )

                st.markdown("**Recommended action**")

                st.write(
                    recommendation["recommendation_text"]
                )

                st.markdown("**Why this matters**")

                st.write(
                    question["recommendation_rationale"]
                )

                st.markdown("**Supporting sources**")

                st.write(question["source_reference"])

    st.divider()

    st.header("Response details")

    st.write(
        "Review the original responses and evidence "
        "used to generate the assessment results."
    )

    for dimension_id, dimension_name in dimensions.items():

        with st.expander(
            f"D{dimension_id:02d}: {dimension_name}"
        ):

            dimension_responses = [
                response
                for response in responses
                if response["dimension_id"] == dimension_id
            ]

            for response in dimension_responses:

                question_id = response["question_id"]
                question = questions[question_id]

                with st.container(border=True):

                    st.markdown(
                        f"**Q{question_id:02d}. "
                        f"{question['title']}**"
                    )

                    st.write(question["question_text"])

                    st.write(
                        f"**Response:** "
                        f"{response['response_value']}"
                    )

                    score = response["score"]

                    st.write(
                        f"**Score:** "
                        f"{score if score is not None else 'N/A'}"
                    )

                    st.write(
                        f"**Finding:** "
                        f"{response['finding_classification']}"
                    )

                    st.markdown("**Evidence or justification**")

                    st.text(
                        response["evidence"]
                        or "No evidence provided."
                    )

    st.divider()

    st.header("Interpreting these results")

    st.info(
        "Unknown responses indicate information gaps, "
        "not confirmed barriers. Not applicable responses "
        "are excluded from scoring and coverage calculations. "
        "Recommendations should be reviewed in the context "
        "of the organization's resources and service users."
    )

    st.warning(
        "DIVA is a preliminary research prototype. "
        "These results are based on self-reported "
        "information and have not been independently "
        "verified. They do not constitute formal "
        "certification or legal compliance verification."
    )



if "pending_navigation" in st.session_state:
    st.session_state["navigation"] = st.session_state.pop(
        "pending_navigation"
    )


with st.sidebar:

    st.title("DIVA")

    st.caption(
        "Digital Inclusion & Visibility Assessment"
    )

    st.caption(
        f"Research prototype | Framework v{FRAMEWORK_VERSION}"
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Home",
            "New assessment",
            "Assessment results"
        ],
        key="navigation"
    )

    st.divider()

    st.caption(
        "MSIT 5910 Capstone Project"
    )

    st.caption(
        "University of the People"
    )

    st.caption(
        "Developed by Eun Bee Cha"
    )


if page == "Home":
    show_home()

elif page == "New assessment":
    show_assessment()

elif page == "Assessment results":
    show_results()
