
DEMO_ORGANIZATION = "BridgePoint Community Services"

DEMO_SERVICE = "Online Community Program Registration"


DEMO_RESPONSES = {

    # D01: Digital Accessibility

    1: {
        "response_value": "Not implemented",
        "evidence": (
            "The registration date picker cannot be "
            "operated using keyboard navigation alone."
        )
    },
    2: {
        "response_value": "Unknown",
        "evidence": (
            "The registration form has not been tested "
            "with screen readers or other assistive technologies."
        )
    },
    3: {
        "response_value": "Partially implemented",
        "evidence": (
            "Most text is readable, but some instructions "
            "use low-contrast grey text."
        )
    },
    4: {
        "response_value": "Partially implemented",
        "evidence": (
            "The form uses short sections, but several "
            "eligibility questions contain unfamiliar terminology."
        )
    },
    5: {
        "response_value": "Not implemented",
        "evidence": (
            "The registration session expires after "
            "15 minutes without a warning or extension option."
        )
    },
    6: {
        "response_value": "Not applicable",
        "evidence": (
            "The service does not require authentication, "
            "account creation or identity verification."
        )
    },

    # D02: Access and Affordability

    7: {
        "response_value": "Implemented",
        "evidence": (
            "The registration form supports mobile phones, "
            "tablets and desktop computers."
        )
    },
    8: {
        "response_value": "Partially implemented",
        "evidence": (
            "The form is primarily text-based, but the "
            "registration page contains large promotional images."
        )
    },
    9: {
        "response_value": "Implemented",
        "evidence": (
            "Registration and community programs are free. "
            "No paid software or subscription is required."
        )
    },
    10: {
        "response_value": "Partially implemented",
        "evidence": (
            "No account is required, but the form does not "
            "provide guidance for people using shared devices."
        )
    },
    11: {
        "response_value": "Partially implemented",
        "evidence": (
            "No external account is required, but "
            "participants must provide an email address."
        )
    },
    12: {
        "response_value": "Implemented",
        "evidence": (
            "Participants without personal devices can use "
            "computers at the community centre with staff assistance."
        )
    },

    # D03: Digital Literacy and User Support

    13: {
        "response_value": "Partially implemented",
        "evidence": (
            "Basic instructions are provided, but the form "
            "assumes users understand online form conventions."
        )
    },
    14: {
        "response_value": "Implemented",
        "evidence": (
            "Registration instructions describe the required "
            "information and explain the submission process."
        )
    },
    15: {
        "response_value": "Implemented",
        "evidence": (
            "A telephone support number and staff email "
            "address are available on the registration page."
        )
    },
    16: {
        "response_value": "Implemented",
        "evidence": (
            "Staff assist participants with registration "
            "at the community centre when requested."
        )
    },
    17: {
        "response_value": "Not implemented",
        "evidence": (
            "Participants receive no guidance about "
            "recognizing fraudulent registration links or messages."
        )
    },
    18: {
        "response_value": "Partially implemented",
        "evidence": (
            "Occasional digital literacy workshops are "
            "available, but they are not consistently scheduled."
        )
    },

    # D04: Inclusive Service Delivery

    19: {
        "response_value": "Partially implemented",
        "evidence": (
            "Telephone registration is available, but "
            "this option is not advertised on the registration page."
        )
    },
    20: {
        "response_value": "Not implemented",
        "evidence": (
            "Online registrations are processed immediately, "
            "while telephone registrations may take several days."
        )
    },
    21: {
        "response_value": "Partially implemented",
        "evidence": (
            "Some promotional materials are translated, "
            "but the registration form is available only in English."
        )
    },
    22: {
        "response_value": "Implemented",
        "evidence": (
            "Participants can request accommodations "
            "through staff without providing medical documentation."
        )
    },
    23: {
        "response_value": "Unknown",
        "evidence": (
            "The organization has not reviewed registration "
            "content with culturally diverse community members."
        )
    },
    24: {
        "response_value": "Not implemented",
        "evidence": (
            "No assessment has examined how disability, "
            "language and financial barriers may overlap."
        )
    },

    # D05: Privacy and Data Protection

    25: {
        "response_value": "Partially implemented",
        "evidence": (
            "Most collected information is necessary, "
            "but the form also requires a full residential address "
            "without a documented operational need."
        )
    },
    26: {
        "response_value": "Partially implemented",
        "evidence": (
            "A privacy policy is available, but it uses "
            "technical language and is difficult to understand."
        )
    },
    27: {
        "response_value": "Not implemented",
        "evidence": (
            "Consent to receive promotional emails is "
            "combined with mandatory registration consent."
        )
    },
    28: {
        "response_value": "Not applicable",
        "evidence": (
            "The service does not require identity documents "
            "or formal identity verification."
        )
    },
    29: {
        "response_value": "Unknown",
        "evidence": (
            "Privacy risks affecting participants using "
            "shared or monitored devices have not been evaluated."
        )
    },
    30: {
        "response_value": "Partially implemented",
        "evidence": (
            "Staff access is restricted, but there is no "
            "documented schedule for deleting registration records."
        )
    },

    # D06: Governance and Accountability

    31: {
        "response_value": "Partially implemented",
        "evidence": (
            "The program manager informally oversees "
            "accessibility concerns, but responsibilities "
            "are not clearly assigned."
        )
    },
    32: {
        "response_value": "Not implemented",
        "evidence": (
            "Community members were not involved in "
            "designing or testing the registration process."
        )
    },
    33: {
        "response_value": "Not implemented",
        "evidence": (
            "The registration platform was selected without "
            "documented accessibility or inclusion criteria."
        )
    },
    34: {
        "response_value": "Implemented",
        "evidence": (
            "Participants can report registration difficulties "
            "by telephone, email or in person. Staff record "
            "and respond to reported issues."
        )
    },
    35: {
        "response_value": "Not implemented",
        "evidence": (
            "The organization tracks registration totals "
            "but does not monitor barriers to participation."
        )
    },
    36: {
        "response_value": "Partially implemented",
        "evidence": (
            "Staff make improvements when problems arise, "
            "but there is no scheduled inclusion review."
        )
    }
}


def get_demo_responses():
    """Return an independent copy of the fictional responses."""

    return {
        question_id: response.copy()
        for question_id, response in DEMO_RESPONSES.items()
    }


if __name__ == "__main__":

    from assessment import validate_assessment
    from scoring import calculate_assessment_results
    from assessment_framework import get_dimensions

    validate_assessment(
        DEMO_ORGANIZATION,
        DEMO_SERVICE,
        True,
        get_demo_responses()
    )

    print("DIVA Demonstration Scenario")
    print("-" * 40)
    print(f"Organization: {DEMO_ORGANIZATION}")
    print(f"Service: {DEMO_SERVICE}")
    print(f"Responses: {len(DEMO_RESPONSES)}")

    response_values = {
        question_id: response["response_value"]
        for question_id, response in DEMO_RESPONSES.items()
    }

    results = calculate_assessment_results(response_values)

    print("\nExpected dimension results:")

    for dimension in get_dimensions():

        result = results[dimension["dimension_id"]]

        print(
            f"{dimension['name']}: "
            f"Score {result['dimension_score']}% | "
            f"Coverage {result['coverage']}%"
        )

    print("\nDemonstration scenario validated successfully.")
