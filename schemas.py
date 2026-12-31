from pydantic import ConfigDict, Field, BaseModel


class ChanelMessage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    unique_key: str
    regions: list[str]
    notification_types: list[str] = Field(validation_alias="notificationTypes")
    message: str = Field(alias="textPlain")


def parse_message(data: dict) -> ChanelMessage:
    return ChanelMessage.model_validate(data)


class ModelResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    regions: list[str]
    notification_types: list[str]
    message: str
