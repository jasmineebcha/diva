-- DIVA: Digital Inclusion & Visibility Assessment
-- Database schema
-- Framework version: 0.1
-- Unit 4: Initial System Implementation

PRAGMA foreign_keys = ON;

-- 1. Assessment dimensions
CREATE TABLE IF NOT EXISTS dimensions (
    dimension_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    description TEXT NOT NULL
);

-- 2. Assessment questions
CREATE TABLE IF NOT EXISTS questions (
    question_id INTEGER PRIMARY KEY,
    dimension_id INTEGER NOT NULL,
    question_text TEXT NOT NULL,
    guidance TEXT NOT NULL,
    source_reference TEXT NOT NULL,
    FOREIGN KEY (dimension_id)
        REFERENCES dimensions(dimension_id)
);

-- 3. Assessment records
CREATE TABLE IF NOT EXISTS assessments (
    assessment_id INTEGER PRIMARY KEY,
    organization_name TEXT NOT NULL,
    service_name TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    framework_version TEXT NOT NULL,
    disclosure_acknowledged INTEGER NOT NULL
        CHECK (disclosure_acknowledged IN (0, 1)),
    status TEXT NOT NULL DEFAULT 'draft'
        CHECK (status IN ('draft', 'completed')),
    CHECK (
        status != 'completed'
        OR disclosure_acknowledged = 1
    )
);

-- 4. Individual assessment responses
CREATE TABLE IF NOT EXISTS responses (
    response_id INTEGER PRIMARY KEY,
    assessment_id INTEGER NOT NULL,
    question_id INTEGER NOT NULL,
    response_value TEXT NOT NULL CHECK (
        response_value IN (
            'Implemented',
            'Partially implemented',
            'Not implemented',
            'Unknown',
            'Not applicable'
        )
    ),
    evidence TEXT,
    score INTEGER,
    finding_classification TEXT NOT NULL,
    FOREIGN KEY (assessment_id)
        REFERENCES assessments(assessment_id),
    FOREIGN KEY (question_id)
        REFERENCES questions(question_id),
    UNIQUE (assessment_id, question_id),
    CHECK (
        (response_value = 'Implemented'
            AND score IS 2)
        OR
        (response_value = 'Partially implemented'
            AND score IS 1)
        OR
        (response_value = 'Not implemented'
            AND score IS 0)
        OR
        (response_value IN ('Unknown', 'Not applicable')
            AND score IS NULL)
    ),
    CHECK (
        (response_value = 'Implemented'
            AND finding_classification =
                'No barrier identified for this item')
        OR
        (response_value = 'Partially implemented'
            AND finding_classification =
                'Improvement opportunity')
        OR
        (response_value = 'Not implemented'
            AND finding_classification =
                'Identified barrier')
        OR
        (response_value = 'Unknown'
            AND finding_classification =
                'Further investigation required')
        OR
        (response_value = 'Not applicable'
            AND finding_classification =
                'Outside assessment scope')
    )
);

-- 5. Calculated dimension results
CREATE TABLE IF NOT EXISTS dimension_results (
    result_id INTEGER PRIMARY KEY,
    assessment_id INTEGER NOT NULL,
    dimension_id INTEGER NOT NULL,
    dimension_score REAL CHECK (
        dimension_score BETWEEN 0 AND 100
    ),
    coverage REAL CHECK (
        coverage BETWEEN 0 AND 100
    ),
    FOREIGN KEY (assessment_id)
        REFERENCES assessments(assessment_id),
    FOREIGN KEY (dimension_id)
        REFERENCES dimensions(dimension_id),
    UNIQUE (assessment_id, dimension_id)
);

-- 6. Assessment recommendations
CREATE TABLE IF NOT EXISTS recommendations (
    recommendation_id INTEGER PRIMARY KEY,
    response_id INTEGER NOT NULL,
    recommendation_text TEXT NOT NULL,
    FOREIGN KEY (response_id)
        REFERENCES responses(response_id)
);
