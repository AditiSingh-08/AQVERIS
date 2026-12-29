
from pydantic import ValidationError

from app.models import (
    Evidence,
    Overview,
    Audience,
    ContactEmail,
    Person,
    Leadership,
    CompanyReport,
)


def main():

    evidence = Evidence(
        url="https://www.postman.com/company/about-postman/",
        excerpt="Postman is an API platform for developers."
    )

    report = CompanyReport(
        company_name="Postman",
        domain="postman.com",

        overview=Overview(
            value="Postman provides an API platform. It helps teams build and test APIs.",
            status="supported",
            evidence=[evidence]
        ),

        audience=Audience(
            value="Developers and API teams",
            status="supported",
            evidence=[evidence]
        ),

        contact_emails=[
            ContactEmail(
                email="info@postman.com",
                status="supported",
                evidence=[evidence]
            )
        ],

        leadership=Leadership(
            people=[
                Person(
                    name="Example Person",
                    role="CEO",
                    evidence=[evidence]
                )
            ],
            status="supported"
        ),

        confidence_score=0.85
    )

    print("\n--- VALID COMPANY REPORT ---")
    print(report.model_dump_json(indent=2))

    print("\n--- TESTING INVALID CONFIDENCE SCORE ---")

    try:
        CompanyReport(
            **{
                **report.model_dump(),
                "confidence_score": 1.5
            }
        )

    except ValidationError as error:
        print("Validation correctly rejected invalid score!")
        print(error)


if __name__ == "__main__":
    main()
