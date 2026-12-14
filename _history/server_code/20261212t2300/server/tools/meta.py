from anvil.server import get_app_origin, get_session_id
from .module import module


def meta():
    utils = module("utils")
    meta = utils.meta
    meta._(session=get_session_id())
    return meta


meta = meta()
