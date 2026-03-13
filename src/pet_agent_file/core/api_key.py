"""API Key 鉴权与黑名单

校验请求头中的 X-API-Key，非法或黑名单 Key 拒绝访问。
"""
from typing import FrozenSet, Tuple

from pet_agent_file.config import settings


def _parse_keys(value: str) -> FrozenSet[str]:
    """解析逗号分隔的 Key 列表，去除空白与空串"""
    if not value or not value.strip():
        return frozenset()
    return frozenset(k.strip() for k in value.split(",") if k.strip())


def get_valid_api_keys() -> FrozenSet[str]:
    """获取合法 API Key 集合"""
    return _parse_keys(settings.API_KEYS)


def get_blacklist() -> FrozenSet[str]:
    """获取 API Key 黑名单"""
    return _parse_keys(settings.API_KEY_BLACKLIST)


def validate_api_key(api_key: str) -> Tuple[bool, str]:
    """校验 API Key

    Returns:
        (是否通过, 失败原因)
    """
    if not api_key:
        return False, "缺少 API Key"
    blacklist = get_blacklist()
    if api_key in blacklist:
        return False, "API Key 已被禁用"
    valid_keys = get_valid_api_keys()
    if not valid_keys:
        return False, "未配置合法 API Key"
    if api_key not in valid_keys:
        return False, "无效的 API Key"
    return True, ""
