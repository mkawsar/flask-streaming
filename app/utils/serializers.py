from bson import ObjectId


def serialize_doc(document):
    if document is None:
        return None

    result = dict(document)
    if "_id" in result:
        result["id"] = str(result.pop("_id"))

    for key, value in result.items():
        if isinstance(value, ObjectId):
            result[key] = str(value)
    return result
