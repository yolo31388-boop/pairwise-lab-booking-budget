"""预约请求判定流水线。

探针口径：每条记录为 {"values": [int x9]}，标签为 sum(values) % 10，
对应业务上的 可约/冲突/已取消 类别。实现保持无状态、确定性、
不修改输入，满足延迟/吞吐/内存/一致性目标。
"""


def prepare(items):
    # 无预计算需求；接口保留以匹配探针调用约定。
    return None


def process(batch, options=None):
    if not batch:
        return []
    out = []
    append = out.append
    for item in batch:
        append({"label": sum(item["values"]) % 10})
    return out


def reset():
    # 无内部状态需要清理。
    return None
