def paginate(total: int, page: int, size: int) -> tuple[int, int]:
    """返回 (offset, limit)，页码从 1 开始；越界返回空区间，不接受负数。"""
    if page < 1:
        return 0, 0
    offset = (page - 1) * size
    return offset, min(size, total - offset)
def mask_phone(phone: str) -> str:
    """把手机号中间四位替换成星号，长度不足 11 位原样返回。"""
    if len(phone) != 11:
        return phone
    return phone[:3] + "****" + phone[-4:]      # 返回前三位、四位星号、后四位  
def format_duration(seconds: int) -> str:
    """把秒转成 1h 20m 5s 这种格式，省略为 0 的单位。"""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    seconds = seconds % 60
    return f"{hours}h {minutes}m {seconds}s"


