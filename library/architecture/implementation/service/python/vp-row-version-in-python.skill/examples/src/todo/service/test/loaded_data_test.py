"""Corrupt PostgreSQL rows are service failures, paired with caller-invalid controls."""
import asyncio
import pytest
from todo.api.core.rpcstatus.rpcstatus import Code, of, http_status
from todo.domain.entity import Item
from todo.infrastructure import postgres
from todo.infrastructure.postgres import migrations, postgrestest
from todo.infrastructure.postgres.tables import ItemRow
from todo.service import ItemLists
from todo.shared.errors import kind_of
from sqlalchemy import text

@pytest.mark.parametrize("title", ["   ", "x" * 101])
def test_rejected_stored_title_is_internal(title: str) -> None:
    async def check() -> None:
        scenario = await postgrestest.create()
        database = postgres.Database(scenario.config)
        try:
            await postgres.migrate(database, migrations.LOCATION)
            async with database.engine().begin() as connection:
                await connection.execute(text("INSERT INTO list_items(list_id,title,done) VALUES (:list,:title,false)"), {"list": "corrupt-list", "title": title})
            with pytest.raises(RuntimeError) as caught:
                await ItemLists(postgres.Repository(database, ItemRow)).items("corrupt-list")
            error = caught.value
            assert kind_of(error) is None
            assert of(error) == (Code.INTERNAL, "internal error")
            assert http_status(of(error)[0]) == 500
            assert "stored item" in str(error) and "corrupt-list" in str(error)
            assert error.__cause__ is None
            with pytest.raises(Exception) as caller:
                Item(title)
            assert of(caller.value)[0] == Code.INVALID_ARGUMENT
        finally:
            await database.close()
            await scenario.drop()
    asyncio.run(check())
