import json

import pytest


@pytest.mark.xfail(
    strict=True,
    reason=(
        "handlers.py registers the example route under the "
        "'jupyterlab-in-platform-support' namespace instead of "
        "'jupyterlab-va-nb-assistant'; pending a decision on the route"
    ),
)
async def test_get_example(jp_fetch):
    # When
    response = await jp_fetch("jupyterlab-va-nb-assistant", "get-example")

    # Then
    assert response.code == 200
    payload = json.loads(response.body)
    assert payload == {
        "data": "This is /jupyterlab-va-nb-assistant/get-example endpoint!"
    }