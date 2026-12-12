from pydantic import (
    BaseModel,
    Field,
    field_validator
)


class QuestionRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=500
    )

    top_k: int = Field(
        default=3,
        ge=1,
        le=10
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value):

        value = value.strip()

        if not value:
            raise ValueError(
                "Question cannot be blank"
            )

        return value


class QuestionResponse(BaseModel):

    answer: str
    sources: list[str]
