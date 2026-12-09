from langchain_core.tools import tool

@tool
def search_events(location: str) -> str:
    """
    Find events happening in a particular location.
    """

    results = get_events_from_db(location)

    return str(results)


@tool
def get_tourist_places(location: str) -> str:
    """
    Find tourist attractions around a location.
    """

    results = get_places_from_db(location)

    return str(results)
