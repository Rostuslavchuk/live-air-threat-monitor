from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text, String
from sqlalchemy.dialects.postgresql import ARRAY

from database import Base


class NewsData(Base):
    __tablename__ = "news_data"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    unique_key: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)

    regions: Mapped[list[str]] = mapped_column(
        ARRAY(String), default=list, nullable=False
    )

    notification_types: Mapped[list[str]] = mapped_column(
        ARRAY(String), default=list, nullable=False
    )

    message: Mapped[str] = mapped_column(Text, nullable=False)
