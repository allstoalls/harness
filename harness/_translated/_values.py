from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
from harness._translated.units.packages.client.ui_primitives.src.client import ongoingLoaderClock_0c0aa1fbff as unit_15898155940a
from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563

def _zero_25eaeffadb79e2():
    return False

def _copy_25eaeffadb79e2(value, deep=False):
    return value

def _store_25eaeffadb79e2(previous, value):
    return value

def _equal_25eaeffadb79e2(left, right):
    return left == right

def _zero_c4c6dfa582008f():
    return ''

def _copy_c4c6dfa582008f(value, deep=False):
    return value

def _store_c4c6dfa582008f(previous, value):
    return value

def _equal_c4c6dfa582008f(left, right):
    return left == right

def _zero_062cc0f1afef0c():
    return None

def _copy_062cc0f1afef0c(value, deep=False):
    return value

def _store_062cc0f1afef0c(previous, value):
    return value

def _equal_062cc0f1afef0c(left, right):
    return left == right

def _zero_11efafe1fea7bd():
    return unit_15898155940a.Type_packages_client_ui_primitives_src_client_b26a3b57f5._empty_0

def _copy_11efafe1fea7bd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_15898155940a.Type_packages_client_ui_primitives_src_client_b26a3b57f5(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_15898155940a.Type_packages_client_ui_primitives_src_client_b26a3b57f5(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_11efafe1fea7bd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_11efafe1fea7bd(previous, value):
    if not isinstance(previous, unit_15898155940a.Type_packages_client_ui_primitives_src_client_b26a3b57f5) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_11efafe1fea7bd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_53c580655e79f7():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, [_Cell(_zero_5abfb61b217a7a()), _Cell(_zero_cf47aa713f0633())])

def _copy_53c580655e79f7(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, (payload[0].get(), payload[1].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, [_Cell(_copy_5abfb61b217a7a(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(1, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_53c580655e79f7(value, operands):
    tag = value.tag
    if operands is None and type(value._payload) is tuple and 0 <= tag < 3 and (True, False, False,)[tag]:
        return tag
    if tag == 0:
        field0 = value._read(0)
        value._read(1)
        if operands is not None:
            operands.append(field0)
        return tag
    retained = _copy_53c580655e79f7(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_53c580655e79f7(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_5abfb61b217a7a(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_53c580655e79f7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_5abfb61b217a7a(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 1:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_f902fbded23d74():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, [_Cell(_zero_610c774f96af8c())])

def _copy_f902fbded23d74(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, [_Cell(_copy_610c774f96af8c(value.cells[0].get(), deep))])
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, [_Cell(_copy_5abfb61b217a7a(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, [_Cell(_copy_5abfb61b217a7a(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(3, [_Cell(_copy_53c580655e79f7(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(4, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, [_Cell(_copy_9d25841688b9ee(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f902fbded23d74(value, operands):
    tag = value.tag
    if operands is None and type(value._payload) is tuple and 0 <= tag < 6 and (True, True, True, False, False, True,)[tag]:
        return tag
    if tag == 0:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 1:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 2:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 5:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    retained = _copy_f902fbded23d74(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_f902fbded23d74(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_610c774f96af8c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_5abfb61b217a7a(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_5abfb61b217a7a(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_53c580655e79f7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_9d25841688b9ee(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_f902fbded23d74(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_610c774f96af8c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 1:
        return _equal_5abfb61b217a7a(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_5abfb61b217a7a(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_53c580655e79f7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 4:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_9d25841688b9ee(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_f50207fca4beaf():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd._empty_0

def _copy_f50207fca4beaf(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f50207fca4beaf(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b11,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f50207fca4beaf(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f50207fca4beaf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_bd2038ed2e069f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, [])

def _copy_bd2038ed2e069f(value, deep=False):
    if value.tag == 0:
        return value
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, [_Cell(_copy_edb6342dcecc44(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, [_Cell(_copy_fc5c3c7f2e2445(value.cells[0].get(), deep))])
    if value.tag == 3:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, [_Cell(_copy_870fcc7e178af6(value.cells[0].get(), deep)), _Cell(_copy_d342069ceb08bf(value.cells[1].get(), deep)), _Cell(_copy_c5bf2a83e3d390(value.cells[2].get(), deep))])
    if value.tag == 4:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_eced0ae29df9d7(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(6, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep)), _Cell(_copy_722c8d56560652(value.cells[1].get(), deep)), _Cell(_copy_870fcc7e178af6(value.cells[2].get(), deep))])
    if value.tag == 7:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[1].get(), deep))])
    if value.tag == 8:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 9:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[1].get(), deep))])
    if value.tag == 10:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[1].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 11:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(11, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9be3972a976d0c(value.cells[1].get(), deep)), _Cell(_copy_722c8d56560652(value.cells[2].get(), deep))])
    if value.tag == 12:
        return value
    if value.tag == 13:
        return value
    if value.tag == 14:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, [_Cell(_copy_8c7fe72ef95c07(value.cells[0].get(), deep))])
    if value.tag == 15:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(15, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_722c8d56560652(value.cells[3].get(), deep))])
    if value.tag == 16:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, [_Cell(_copy_cdae87055b2950(value.cells[0].get(), deep)), _Cell(_copy_d8847f56c7b987(value.cells[1].get(), deep)), _Cell(_copy_9362493d4f1905(value.cells[2].get(), deep)), _Cell(_copy_141885695f4d02(value.cells[3].get(), deep)), _Cell(_copy_8a2338099b6597(value.cells[4].get(), deep))])
    if value.tag == 17:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, [_Cell(_copy_76f12d64a3ccce(value.cells[0].get(), deep))])
    if value.tag == 18:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, [_Cell(_copy_76f12d64a3ccce(value.cells[0].get(), deep))])
    if value.tag == 19:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, [_Cell(_copy_da3d4d13303018(value.cells[0].get(), deep))])
    if value.tag == 20:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, [_Cell(_copy_da3d4d13303018(value.cells[0].get(), deep))])
    if value.tag == 21:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep))])
    if value.tag == 22:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(22, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_1228964c3a7dc7(value.cells[2].get(), deep))])
    if value.tag == 23:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, [_Cell(_copy_83c659d2a79fdb(value.cells[0].get(), deep))])
    if value.tag == 24:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, [_Cell(_copy_765b31aad12408(value.cells[0].get(), deep))])
    if value.tag == 25:
        return value
    if value.tag == 26:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, [_Cell(_copy_01ef6fcdf74d97(value.cells[0].get(), deep))])
    if value.tag == 27:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, [_Cell(_copy_67e4d28a8adffe(value.cells[0].get(), deep))])
    if value.tag == 28:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, [_Cell(_copy_803180653e93d5(value.cells[0].get(), deep))])
    if value.tag == 29:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, [_Cell(_copy_e57cb62bf5f942(value.cells[0].get(), deep))])
    if value.tag == 30:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, [_Cell(_copy_5fce046e5e7ee5(value.cells[0].get(), deep)), _Cell(_copy_75995234d42b61(value.cells[1].get(), deep))])
    if value.tag == 31:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, [_Cell(_copy_e2b4d4fa1c7a00(value.cells[0].get(), deep))])
    if value.tag == 32:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(), payload[5].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[3].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[4].get(), deep)), _Cell(_copy_870fcc7e178af6(value.cells[5].get(), deep))])
    if value.tag == 33:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, [_Cell(_copy_8a9aaadacfd8e0(value.cells[0].get(), deep))])
    if value.tag == 34:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, [_Cell(_copy_7151989bb41cfb(value.cells[0].get(), deep))])
    if value.tag == 35:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [_Cell(_copy_8c7fe72ef95c07(value.cells[0].get(), deep)), _Cell(_copy_ce16abd79699d0(value.cells[1].get(), deep))])
    if value.tag == 36:
        return value
    if value.tag == 37:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bd2038ed2e069f(value, operands):
    tag = value.tag
    if operands is None and type(value._payload) is tuple and 0 <= tag < 38 and (True, True, True, True, True, True, False, True, True, True, True, False, True, True, True, False, True, True, True, True, True, False, False, True, True, True, True, True, True, True, True, True, True, True, True, False, True, True,)[tag]:
        return tag
    if tag == 0:
        return tag
    if tag == 1:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 2:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 3:
        field0 = value._read(0)
        field1 = value._read(1)
        field2 = value._read(2)
        if operands is not None:
            operands.append(field0)
            operands.append(field1)
            operands.append(field2)
        return tag
    if tag == 4:
        value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 5:
        value._read(0)
        field1 = value._read(1)
        value._read(2)
        value._read(3)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 7:
        value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 8:
        value._read(0)
        return tag
    if tag == 9:
        value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 10:
        value._read(0)
        field1 = value._read(1)
        field2 = value._read(2)
        value._read(3)
        if operands is not None:
            operands.append(field1)
            operands.append(field2)
        return tag
    if tag == 12:
        return tag
    if tag == 13:
        return tag
    if tag == 14:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 16:
        field0 = value._read(0)
        field1 = value._read(1)
        field2 = value._read(2)
        field3 = value._read(3)
        field4 = value._read(4)
        if operands is not None:
            operands.append(field0)
            operands.append(field1)
            operands.append(field2)
            operands.append(field3)
            operands.append(field4)
        return tag
    if tag == 17:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 18:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 19:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 20:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 23:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 24:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 25:
        return tag
    if tag == 26:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 27:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 28:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 29:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 30:
        field0 = value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field0)
            operands.append(field1)
        return tag
    if tag == 31:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 32:
        value._read(0)
        field1 = value._read(1)
        value._read(2)
        value._read(3)
        field4 = value._read(4)
        field5 = value._read(5)
        if operands is not None:
            operands.append(field1)
            operands.append(field4)
            operands.append(field5)
        return tag
    if tag == 33:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 34:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 36:
        return tag
    if tag == 37:
        return tag
    retained = _copy_bd2038ed2e069f(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_bd2038ed2e069f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_edb6342dcecc44(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_fc5c3c7f2e2445(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_870fcc7e178af6(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d342069ceb08bf(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_c5bf2a83e3d390(previous.cells[2].value, values[2])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_765b31aad12408(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_eced0ae29df9d7(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 6:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_722c8d56560652(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_870fcc7e178af6(previous.cells[2].value, values[2])
        return previous
    if value.tag == 7:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_765b31aad12408(previous.cells[1].value, values[1])
        return previous
    if value.tag == 8:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        return previous
    if value.tag == 9:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_765b31aad12408(previous.cells[1].value, values[1])
        return previous
    if value.tag == 10:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_765b31aad12408(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_765b31aad12408(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 11:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9be3972a976d0c(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_722c8d56560652(previous.cells[2].value, values[2])
        return previous
    if value.tag == 12:
        return previous
    if value.tag == 13:
        return previous
    if value.tag == 14:
        previous.cells[0].value = _store_8c7fe72ef95c07(previous.cells[0].value, values[0])
        return previous
    if value.tag == 15:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_25eaeffadb79e2(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_722c8d56560652(previous.cells[3].value, values[3])
        return previous
    if value.tag == 16:
        previous.cells[0].value = _store_cdae87055b2950(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d8847f56c7b987(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_9362493d4f1905(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_141885695f4d02(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_8a2338099b6597(previous.cells[4].value, values[4])
        return previous
    if value.tag == 17:
        previous.cells[0].value = _store_76f12d64a3ccce(previous.cells[0].value, values[0])
        return previous
    if value.tag == 18:
        previous.cells[0].value = _store_76f12d64a3ccce(previous.cells[0].value, values[0])
        return previous
    if value.tag == 19:
        previous.cells[0].value = _store_da3d4d13303018(previous.cells[0].value, values[0])
        return previous
    if value.tag == 20:
        previous.cells[0].value = _store_da3d4d13303018(previous.cells[0].value, values[0])
        return previous
    if value.tag == 21:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        return previous
    if value.tag == 22:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_1228964c3a7dc7(previous.cells[2].value, values[2])
        return previous
    if value.tag == 23:
        previous.cells[0].value = _store_83c659d2a79fdb(previous.cells[0].value, values[0])
        return previous
    if value.tag == 24:
        previous.cells[0].value = _store_765b31aad12408(previous.cells[0].value, values[0])
        return previous
    if value.tag == 25:
        return previous
    if value.tag == 26:
        previous.cells[0].value = _store_01ef6fcdf74d97(previous.cells[0].value, values[0])
        return previous
    if value.tag == 27:
        previous.cells[0].value = _store_67e4d28a8adffe(previous.cells[0].value, values[0])
        return previous
    if value.tag == 28:
        previous.cells[0].value = _store_803180653e93d5(previous.cells[0].value, values[0])
        return previous
    if value.tag == 29:
        previous.cells[0].value = _store_e57cb62bf5f942(previous.cells[0].value, values[0])
        return previous
    if value.tag == 30:
        previous.cells[0].value = _store_5fce046e5e7ee5(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_75995234d42b61(previous.cells[1].value, values[1])
        return previous
    if value.tag == 31:
        previous.cells[0].value = _store_e2b4d4fa1c7a00(previous.cells[0].value, values[0])
        return previous
    if value.tag == 32:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_f1ca25e7a6e0a6(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_25eaeffadb79e2(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_f1ca25e7a6e0a6(previous.cells[4].value, values[4])
        previous.cells[5].value = _store_870fcc7e178af6(previous.cells[5].value, values[5])
        return previous
    if value.tag == 33:
        previous.cells[0].value = _store_8a9aaadacfd8e0(previous.cells[0].value, values[0])
        return previous
    if value.tag == 34:
        previous.cells[0].value = _store_7151989bb41cfb(previous.cells[0].value, values[0])
        return previous
    if value.tag == 35:
        previous.cells[0].value = _store_8c7fe72ef95c07(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_ce16abd79699d0(previous.cells[1].value, values[1])
        return previous
    if value.tag == 36:
        return previous
    if value.tag == 37:
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_bd2038ed2e069f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_edb6342dcecc44(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_fc5c3c7f2e2445(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_870fcc7e178af6(left.cells[0].get(), right.cells[0].get()) and _equal_d342069ceb08bf(left.cells[1].get(), right.cells[1].get()) and _equal_c5bf2a83e3d390(left.cells[2].get(), right.cells[2].get())
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_765b31aad12408(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_eced0ae29df9d7(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 6:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get()) and _equal_722c8d56560652(left.cells[1].get(), right.cells[1].get()) and _equal_870fcc7e178af6(left.cells[2].get(), right.cells[2].get())
    if left.tag == 7:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_765b31aad12408(left.cells[1].get(), right.cells[1].get())
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get())
    if left.tag == 9:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_765b31aad12408(left.cells[1].get(), right.cells[1].get())
    if left.tag == 10:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_765b31aad12408(left.cells[1].get(), right.cells[1].get()) and _equal_765b31aad12408(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 11:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9be3972a976d0c(left.cells[1].get(), right.cells[1].get()) and _equal_722c8d56560652(left.cells[2].get(), right.cells[2].get())
    if left.tag == 12:
        return True
    if left.tag == 13:
        return True
    if left.tag == 14:
        return _equal_8c7fe72ef95c07(left.cells[0].get(), right.cells[0].get())
    if left.tag == 15:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_25eaeffadb79e2(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_722c8d56560652(left.cells[3].get(), right.cells[3].get())
    if left.tag == 16:
        return _equal_cdae87055b2950(left.cells[0].get(), right.cells[0].get()) and _equal_d8847f56c7b987(left.cells[1].get(), right.cells[1].get()) and _equal_9362493d4f1905(left.cells[2].get(), right.cells[2].get()) and _equal_141885695f4d02(left.cells[3].get(), right.cells[3].get()) and _equal_8a2338099b6597(left.cells[4].get(), right.cells[4].get())
    if left.tag == 17:
        return _equal_76f12d64a3ccce(left.cells[0].get(), right.cells[0].get())
    if left.tag == 18:
        return _equal_76f12d64a3ccce(left.cells[0].get(), right.cells[0].get())
    if left.tag == 19:
        return _equal_da3d4d13303018(left.cells[0].get(), right.cells[0].get())
    if left.tag == 20:
        return _equal_da3d4d13303018(left.cells[0].get(), right.cells[0].get())
    if left.tag == 21:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get())
    if left.tag == 22:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_1228964c3a7dc7(left.cells[2].get(), right.cells[2].get())
    if left.tag == 23:
        return _equal_83c659d2a79fdb(left.cells[0].get(), right.cells[0].get())
    if left.tag == 24:
        return _equal_765b31aad12408(left.cells[0].get(), right.cells[0].get())
    if left.tag == 25:
        return True
    if left.tag == 26:
        return _equal_01ef6fcdf74d97(left.cells[0].get(), right.cells[0].get())
    if left.tag == 27:
        return _equal_67e4d28a8adffe(left.cells[0].get(), right.cells[0].get())
    if left.tag == 28:
        return _equal_803180653e93d5(left.cells[0].get(), right.cells[0].get())
    if left.tag == 29:
        return _equal_e57cb62bf5f942(left.cells[0].get(), right.cells[0].get())
    if left.tag == 30:
        return _equal_5fce046e5e7ee5(left.cells[0].get(), right.cells[0].get()) and _equal_75995234d42b61(left.cells[1].get(), right.cells[1].get())
    if left.tag == 31:
        return _equal_e2b4d4fa1c7a00(left.cells[0].get(), right.cells[0].get())
    if left.tag == 32:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_f1ca25e7a6e0a6(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_25eaeffadb79e2(left.cells[3].get(), right.cells[3].get()) and _equal_f1ca25e7a6e0a6(left.cells[4].get(), right.cells[4].get()) and _equal_870fcc7e178af6(left.cells[5].get(), right.cells[5].get())
    if left.tag == 33:
        return _equal_8a9aaadacfd8e0(left.cells[0].get(), right.cells[0].get())
    if left.tag == 34:
        return _equal_7151989bb41cfb(left.cells[0].get(), right.cells[0].get())
    if left.tag == 35:
        return _equal_8c7fe72ef95c07(left.cells[0].get(), right.cells[0].get()) and _equal_ce16abd79699d0(left.cells[1].get(), right.cells[1].get())
    if left.tag == 36:
        return True
    if left.tag == 37:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ce16abd79699d0():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0

def _copy_ce16abd79699d0(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(1, [_Cell(_copy_3bb2445c2e0182(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ce16abd79699d0(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b1,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ce16abd79699d0(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ce16abd79699d0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_3bb2445c2e0182(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_722c8d56560652():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0

def _copy_722c8d56560652(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 9:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 5:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(6, [_Cell(_copy_1331cf6873bb9a(value.cells[0].get(), deep))])
    if value.tag == 7:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, [_Cell(_copy_f9adc43bc0c01c(value.cells[0].get(), deep))])
    if value.tag == 8:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_722c8d56560652(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 9:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 1, 1, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_722c8d56560652(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_722c8d56560652(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_25eaeffadb79e2(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 6:
        return _equal_1331cf6873bb9a(left._read(0), right._read(0))
    if left.tag == 7:
        return _equal_f9adc43bc0c01c(left._read(0), right._read(0))
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_3d23029fde3656():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0

def _copy_3d23029fde3656(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3d23029fde3656(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b11,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3d23029fde3656(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3d23029fde3656(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_f5aea813c72cd8():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, [_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_15fe35202fe457())])

def _copy_f5aea813c72cd8(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 5:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_15fe35202fe457(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(1, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[2].get(), deep)), _Cell(_copy_c20c2f8f3f45cc(value.cells[3].get(), deep))])
    if value.tag == 2:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(2, [_Cell(_copy_c20c2f8f3f45cc(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(3, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c20c2f8f3f45cc(value.cells[1].get(), deep))])
    if value.tag == 4:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(4, [_Cell(_copy_474b9a2763946a(value.cells[0].get(), deep)), _Cell(_copy_f815f33b202dec(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f5aea813c72cd8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 5:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0b10, 0b1000, 0b1, 0b10, 0b11,)[tag]:
            operands.append(value._payload)
        return tag
    count = (2, 4, 1, 2, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0b10, 0b1000, 0b1, 0b10, 0b11,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0b10, 0b1000, 0b1, 0b10, 0b11,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f5aea813c72cd8(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f5aea813c72cd8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_15fe35202fe457(left._read(1), right._read(1))
    if left.tag == 1:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_c20c2f8f3f45cc(left._read(3), right._read(3))
    if left.tag == 2:
        return _equal_c20c2f8f3f45cc(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c20c2f8f3f45cc(left._read(1), right._read(1))
    if left.tag == 4:
        return _equal_474b9a2763946a(left._read(0), right._read(0)) and _equal_f815f33b202dec(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_cf47aa713f0633():
    return 0.0

def _copy_cf47aa713f0633(value, deep=False):
    return value

def _store_cf47aa713f0633(previous, value):
    return value

def _equal_cf47aa713f0633(left, right):
    return left == right

def _zero_95241f816b2f68():
    return None

def _copy_95241f816b2f68(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_95241f816b2f68(previous, value):
    return value

def _equal_95241f816b2f68(left, right):
    return left == right

def _zero_141885695f4d02():
    return None

def _copy_141885695f4d02(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_141885695f4d02(previous, value):
    return value

def _equal_141885695f4d02(left, right):
    return left == right

def _zero_3bb2445c2e0182():
    return None

def _copy_3bb2445c2e0182(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3bb2445c2e0182(previous, value):
    return value

def _equal_3bb2445c2e0182(left, right):
    return left == right

def _zero_9ac46bd487e389():
    return None

def _copy_9ac46bd487e389(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9ac46bd487e389(previous, value):
    return value

def _equal_9ac46bd487e389(left, right):
    return left == right

def _zero_97ea5c2c70cb8d():
    return None

def _copy_97ea5c2c70cb8d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_97ea5c2c70cb8d(previous, value):
    return value

def _equal_97ea5c2c70cb8d(left, right):
    return left == right

def _zero_f815f33b202dec():
    return None

def _copy_f815f33b202dec(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_f815f33b202dec(previous, value):
    return value

def _equal_f815f33b202dec(left, right):
    return left == right

def _zero_1d131deab8bb3e():
    return None

def _copy_1d131deab8bb3e(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_1d131deab8bb3e(previous, value):
    return value

def _equal_1d131deab8bb3e(left, right):
    return left == right

def _zero_c20c2f8f3f45cc():
    return None

def _copy_c20c2f8f3f45cc(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_c20c2f8f3f45cc(previous, value):
    return value

def _equal_c20c2f8f3f45cc(left, right):
    return left == right

def _zero_a9ffc87a58e786():
    return None

def _copy_a9ffc87a58e786(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_a9ffc87a58e786(previous, value):
    return value

def _equal_a9ffc87a58e786(left, right):
    return left == right

def _zero_3fadd7d0ee056d():
    return None

def _copy_3fadd7d0ee056d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3fadd7d0ee056d(previous, value):
    return value

def _equal_3fadd7d0ee056d(left, right):
    return left == right

def _zero_94d057deab5fca():
    return None

def _copy_94d057deab5fca(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_94d057deab5fca(previous, value):
    return value

def _equal_94d057deab5fca(left, right):
    return left == right

def _zero_8a2338099b6597():
    return None

def _copy_8a2338099b6597(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_8a2338099b6597(previous, value):
    return value

def _equal_8a2338099b6597(left, right):
    return left == right

def _zero_eced0ae29df9d7():
    return None

def _copy_eced0ae29df9d7(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_eced0ae29df9d7(previous, value):
    return value

def _equal_eced0ae29df9d7(left, right):
    return left == right

def _zero_d8847f56c7b987():
    return None

def _copy_d8847f56c7b987(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_d8847f56c7b987(previous, value):
    return value

def _equal_d8847f56c7b987(left, right):
    return left == right

def _zero_9be3972a976d0c():
    return None

def _copy_9be3972a976d0c(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9be3972a976d0c(previous, value):
    return value

def _equal_9be3972a976d0c(left, right):
    return left == right

def _zero_765b31aad12408():
    return None

def _copy_765b31aad12408(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_765b31aad12408(previous, value):
    return value

def _equal_765b31aad12408(left, right):
    return left == right

def _zero_9362493d4f1905():
    return None

def _copy_9362493d4f1905(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9362493d4f1905(previous, value):
    return value

def _equal_9362493d4f1905(left, right):
    return left == right

def _zero_8c7fe72ef95c07():
    return None

def _copy_8c7fe72ef95c07(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_8c7fe72ef95c07(previous, value):
    return value

def _equal_8c7fe72ef95c07(left, right):
    return left == right

def _zero_cdae87055b2950():
    return None

def _copy_cdae87055b2950(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_cdae87055b2950(previous, value):
    return value

def _equal_cdae87055b2950(left, right):
    return left == right

def _zero_e7db962bb6f774():
    return None

def _copy_e7db962bb6f774(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_e7db962bb6f774(previous, value):
    return value

def _equal_e7db962bb6f774(left, right):
    return left == right

def _zero_5abfb61b217a7a():
    return None

def _copy_5abfb61b217a7a(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_5abfb61b217a7a(previous, value):
    return value

def _equal_5abfb61b217a7a(left, right):
    return left == right

def _zero_789c2abe4fd50d():
    return None

def _copy_789c2abe4fd50d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_789c2abe4fd50d(previous, value):
    return value

def _equal_789c2abe4fd50d(left, right):
    return left == right

def _zero_d6d3d99f4428c1():
    return 0

def _copy_d6d3d99f4428c1(value, deep=False):
    return value

def _store_d6d3d99f4428c1(previous, value):
    return value

def _equal_d6d3d99f4428c1(left, right):
    return left == right

def _zero_78fe137819865d():
    return 0

def _copy_78fe137819865d(value, deep=False):
    return value

def _store_78fe137819865d(previous, value):
    return value

def _equal_78fe137819865d(left, right):
    return left == right

def _zero_cfe2f0202b474f():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_cfe2f0202b474f(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_cfe2f0202b474f(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_cfe2f0202b474f(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_630eb749d9f5a2():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_630eb749d9f5a2(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_630eb749d9f5a2(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_630eb749d9f5a2(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_8be4019fefdd71():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_zero_c4c6dfa582008f(), _zero_870fcc7e178af6())

def _copy_8be4019fefdd71(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_copy_c4c6dfa582008f(value._read(0), deep), _copy_870fcc7e178af6(value._read(1), deep))

def _store_8be4019fefdd71(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_8be4019fefdd71(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_870fcc7e178af6(left._read(1), right._read(1))

def _zero_ca01a3edf303ac():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_ca01a3edf303ac(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_copy_722c8d56560652(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep))

def _store_ca01a3edf303ac(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_ca01a3edf303ac(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3))

def _zero_c5d49321de3398():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_zero_db4fb8d6e37c5d(), _zero_1150e0ca726c9d(), _zero_722c8d56560652(), _zero_870fcc7e178af6(), _zero_5abfb61b217a7a(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_5c6b02d3f12fa9(), _zero_32d72f07c54f67(), _zero_e62c292f220991(), _zero_290a81b0916fed())

def _copy_c5d49321de3398(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_copy_db4fb8d6e37c5d(value._read(0), deep), _copy_1150e0ca726c9d(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_870fcc7e178af6(value._read(3), deep), _copy_5abfb61b217a7a(value._read(4), deep), _copy_722c8d56560652(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_5c6b02d3f12fa9(value._read(9), deep), _copy_32d72f07c54f67(value._read(10), deep), _copy_e62c292f220991(value._read(11), deep), _copy_290a81b0916fed(value._read(12), deep))

def _store_c5d49321de3398(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, _store_722c8d56560652(previous._peek(5), field5))
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_c5d49321de3398(left, right):
    return _equal_db4fb8d6e37c5d(left._read(0), right._read(0)) and _equal_1150e0ca726c9d(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_870fcc7e178af6(left._read(3), right._read(3)) and _equal_5abfb61b217a7a(left._read(4), right._read(4)) and _equal_722c8d56560652(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_5c6b02d3f12fa9(left._read(9), right._read(9)) and _equal_32d72f07c54f67(left._read(10), right._read(10)) and _equal_e62c292f220991(left._read(11), right._read(11)) and _equal_290a81b0916fed(left._read(12), right._read(12))

def _zero_d2da8ac6a07fe1():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(_zero_c4c6dfa582008f(), _zero_a3171f24c2de0e())

def _copy_d2da8ac6a07fe1(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(_copy_c4c6dfa582008f(value._read(0), deep), _copy_a3171f24c2de0e(value._read(1), deep))

def _store_d2da8ac6a07fe1(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_d2da8ac6a07fe1(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_a3171f24c2de0e(left._read(1), right._read(1))

def _zero_c626dc363360bb():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(_zero_870fcc7e178af6(), _zero_870fcc7e178af6(), _zero_d342069ceb08bf(), _zero_cf47aa713f0633(), _zero_f50207fca4beaf())

def _copy_c626dc363360bb(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(_copy_870fcc7e178af6(value._read(0), deep), _copy_870fcc7e178af6(value._read(1), deep), _copy_d342069ceb08bf(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_f50207fca4beaf(value._read(4), deep))

def _store_c626dc363360bb(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_f50207fca4beaf(previous._peek(4), field4))
    return previous

def _equal_c626dc363360bb(left, right):
    return _equal_870fcc7e178af6(left._read(0), right._read(0)) and _equal_870fcc7e178af6(left._read(1), right._read(1)) and _equal_d342069ceb08bf(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_f50207fca4beaf(left._read(4), right._read(4))

def _zero_12959045cee0a0():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(_zero_c4c6dfa582008f(), _zero_f815f33b202dec(), _zero_8c7fe72ef95c07(), _zero_25eaeffadb79e2())

def _copy_12959045cee0a0(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(_copy_c4c6dfa582008f(value._read(0), deep), _copy_f815f33b202dec(value._read(1), deep), _copy_8c7fe72ef95c07(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_12959045cee0a0(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_12959045cee0a0(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_f815f33b202dec(left._read(1), right._read(1)) and _equal_8c7fe72ef95c07(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_5d0463bbe2441f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_5d0463bbe2441f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_5d0463bbe2441f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_5d0463bbe2441f(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_2a346cd6907589():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(_zero_722c8d56560652(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_2a346cd6907589(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(_copy_722c8d56560652(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_2a346cd6907589(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_2a346cd6907589(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_2af3a17dcfec0f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320(_zero_be596f1864d39b(), _zero_722c8d56560652())

def _copy_2af3a17dcfec0f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320(_copy_be596f1864d39b(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep))

def _store_2af3a17dcfec0f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    return previous

def _equal_2af3a17dcfec0f(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1))

def _zero_5fd2aabccec0a2():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24(_zero_7151989bb41cfb(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_5fd2aabccec0a2(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24(_copy_7151989bb41cfb(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_5fd2aabccec0a2(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_5fd2aabccec0a2(left, right):
    return _equal_7151989bb41cfb(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_c14147f4458f9b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(_zero_cf47aa713f0633())

def _copy_c14147f4458f9b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(_copy_cf47aa713f0633(value._read(0), deep))

def _store_c14147f4458f9b(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_c14147f4458f9b(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_d79180cf7320ab():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(_zero_722c8d56560652(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_d79180cf7320ab(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(_copy_722c8d56560652(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_d79180cf7320ab(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_d79180cf7320ab(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_23d0b2766f9122():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(_zero_722c8d56560652(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_722c8d56560652())

def _copy_23d0b2766f9122(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(_copy_722c8d56560652(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_722c8d56560652(value._read(3), deep))

def _store_23d0b2766f9122(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_722c8d56560652(previous._peek(3), field3))
    return previous

def _equal_23d0b2766f9122(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_722c8d56560652(left._read(3), right._read(3))

def _zero_c2ebc3e34ac53c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(_zero_e7db962bb6f774())

def _copy_c2ebc3e34ac53c(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(_copy_e7db962bb6f774(value._read(0), deep))

def _store_c2ebc3e34ac53c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_c2ebc3e34ac53c(left, right):
    return _equal_e7db962bb6f774(left._read(0), right._read(0))

def _zero_6232dd08cc18f3():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2())

def _copy_6232dd08cc18f3(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_6232dd08cc18f3(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_6232dd08cc18f3(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_dcaee5e1ec2b4f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(_zero_f1ca25e7a6e0a6(), _zero_a6c453af4b1e8d())

def _copy_dcaee5e1ec2b4f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(_copy_f1ca25e7a6e0a6(value._read(0), deep), _copy_a6c453af4b1e8d(value._read(1), deep))

def _store_dcaee5e1ec2b4f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_dcaee5e1ec2b4f(left, right):
    return _equal_f1ca25e7a6e0a6(left._read(0), right._read(0)) and _equal_a6c453af4b1e8d(left._read(1), right._read(1))

def _zero_d468c2c2a01066():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(_zero_c4c6dfa582008f(), _zero_f815f33b202dec(), _zero_9ac46bd487e389())

def _copy_d468c2c2a01066(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(_copy_c4c6dfa582008f(value._read(0), deep), _copy_f815f33b202dec(value._read(1), deep), _copy_9ac46bd487e389(value._read(2), deep))

def _store_d468c2c2a01066(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_d468c2c2a01066(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_f815f33b202dec(left._read(1), right._read(1)) and _equal_9ac46bd487e389(left._read(2), right._read(2))

def _zero_ffa7798710883c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_zero_722c8d56560652(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_6594d632575f7a(), _zero_3d23029fde3656(), _zero_cf47aa713f0633(), _zero_bd2038ed2e069f(), _zero_722c8d56560652(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_f1ca25e7a6e0a6(), _zero_870fcc7e178af6())

def _copy_ffa7798710883c(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_copy_722c8d56560652(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_6594d632575f7a(value._read(3), deep), _copy_3d23029fde3656(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep), _copy_bd2038ed2e069f(value._read(6), deep), _copy_722c8d56560652(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep), _copy_25eaeffadb79e2(value._read(10), deep), _copy_c4c6dfa582008f(value._read(11), deep), _copy_f1ca25e7a6e0a6(value._read(12), deep), _copy_870fcc7e178af6(value._read(13), deep))

def _store_ffa7798710883c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_3d23029fde3656(previous._peek(4), field4))
    previous._write(5, field5)
    previous._write(6, _store_bd2038ed2e069f(previous._peek(6), field6))
    previous._write(7, _store_722c8d56560652(previous._peek(7), field7))
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    return previous

def _equal_ffa7798710883c(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_6594d632575f7a(left._read(3), right._read(3)) and _equal_3d23029fde3656(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5)) and _equal_bd2038ed2e069f(left._read(6), right._read(6)) and _equal_722c8d56560652(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9)) and _equal_25eaeffadb79e2(left._read(10), right._read(10)) and _equal_c4c6dfa582008f(left._read(11), right._read(11)) and _equal_f1ca25e7a6e0a6(left._read(12), right._read(12)) and _equal_870fcc7e178af6(left._read(13), right._read(13))

def _zero_2dcceee2ac4ed5():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(_zero_cf47aa713f0633(), _zero_722c8d56560652(), _zero_f2f00db82a41ab(), _zero_f2f00db82a41ab(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633())

def _copy_2dcceee2ac4ed5(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(_copy_cf47aa713f0633(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_f2f00db82a41ab(value._read(2), deep), _copy_f2f00db82a41ab(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep))

def _store_2dcceee2ac4ed5(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_2dcceee2ac4ed5(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_f2f00db82a41ab(left._read(2), right._read(2)) and _equal_f2f00db82a41ab(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5))

def _zero_0be14b106d6fca():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_0be14b106d6fca(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_0be14b106d6fca(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_0be14b106d6fca(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_f89beb651a1347():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_f89beb651a1347(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_f89beb651a1347(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_f89beb651a1347(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_9bf70581218179():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(_zero_919629444f8002(), _zero_4bba190d28f197())

def _copy_9bf70581218179(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(_copy_919629444f8002(value._read(0), deep), _copy_4bba190d28f197(value._read(1), deep))

def _store_9bf70581218179(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_9bf70581218179(left, right):
    return _equal_919629444f8002(left._read(0), right._read(0)) and _equal_4bba190d28f197(left._read(1), right._read(1))

def _zero_b4c7094173daf7():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_b4c7094173daf7(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_722c8d56560652(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_b4c7094173daf7(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, _store_722c8d56560652(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    return previous

def _equal_b4c7094173daf7(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_722c8d56560652(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_80e3a762cc1b5f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(_zero_be596f1864d39b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6())

def _copy_80e3a762cc1b5f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(_copy_be596f1864d39b(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_f1ca25e7a6e0a6(value._read(6), deep))

def _store_80e3a762cc1b5f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    return previous

def _equal_80e3a762cc1b5f(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_f1ca25e7a6e0a6(left._read(6), right._read(6))

def _zero_17e45c25a8e116():
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935(_zero_1066845fa3202e(), _zero_f1ca25e7a6e0a6())

def _copy_17e45c25a8e116(value, deep=False):
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935(_copy_1066845fa3202e(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep))

def _store_17e45c25a8e116(previous, value):
    if not isinstance(previous, unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_17e45c25a8e116(left, right):
    return _equal_1066845fa3202e(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1))

def _zero_aeb51c2363f36d():
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssData_317____200f4f825d(_zero_e8232961b6b850())

def _copy_aeb51c2363f36d(value, deep=False):
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssData_317____200f4f825d(_copy_e8232961b6b850(value._read(0), deep))

def _store_aeb51c2363f36d(previous, value):
    if not isinstance(previous, unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssData_317____200f4f825d):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_aeb51c2363f36d(left, right):
    return _equal_e8232961b6b850(left._read(0), right._read(0))

def _zero_b37bcc5605c8b1():
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssNode_222____d02483c93a(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_be596f1864d39b())

def _copy_b37bcc5605c8b1(value, deep=False):
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssNode_222____d02483c93a(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_be596f1864d39b(value._read(4), deep))

def _store_b37bcc5605c8b1(previous, value):
    if not isinstance(previous, unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssNode_222____d02483c93a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_b37bcc5605c8b1(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_be596f1864d39b(left._read(4), right._read(4))

def _zero_7a19afc30658ef():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_zero_474b9a2763946a(), _zero_c4c6dfa582008f(), _zero_f815f33b202dec(), _zero_9ac46bd487e389())

def _copy_7a19afc30658ef(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_copy_474b9a2763946a(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_f815f33b202dec(value._read(2), deep), _copy_9ac46bd487e389(value._read(3), deep))

def _store_7a19afc30658ef(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_7a19afc30658ef(left, right):
    return _equal_474b9a2763946a(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_f815f33b202dec(left._read(2), right._read(2)) and _equal_9ac46bd487e389(left._read(3), right._read(3))

def _zero_988464ed547062():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c20c2f8f3f45cc())

def _copy_988464ed547062(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c20c2f8f3f45cc(value._read(2), deep))

def _store_988464ed547062(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_988464ed547062(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c20c2f8f3f45cc(left._read(2), right._read(2))

def _zero_4345e7f24b941c():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_zero_2e89a016242f63(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_94d057deab5fca(), _zero_97ea5c2c70cb8d(), _zero_789c2abe4fd50d(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_d4eec66fd519c5(), _zero_d4eec66fd519c5(), _zero_9ea4c5a67790dc(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_722c8d56560652())

def _copy_4345e7f24b941c(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_copy_2e89a016242f63(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_94d057deab5fca(value._read(4), deep), _copy_97ea5c2c70cb8d(value._read(5), deep), _copy_789c2abe4fd50d(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_cf47aa713f0633(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_d4eec66fd519c5(value._read(10), deep), _copy_d4eec66fd519c5(value._read(11), deep), _copy_9ea4c5a67790dc(value._read(12), deep), _copy_25eaeffadb79e2(value._read(13), deep), _copy_cf47aa713f0633(value._read(14), deep), _copy_cf47aa713f0633(value._read(15), deep), _copy_cf47aa713f0633(value._read(16), deep), _copy_25eaeffadb79e2(value._read(17), deep), _copy_722c8d56560652(value._read(18), deep))

def _store_4345e7f24b941c(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    field14 = value._read(14)
    field15 = value._read(15)
    field16 = value._read(16)
    field17 = value._read(17)
    field18 = value._read(18)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    previous._write(14, field14)
    previous._write(15, field15)
    previous._write(16, field16)
    previous._write(17, field17)
    previous._write(18, _store_722c8d56560652(previous._peek(18), field18))
    return previous

def _equal_4345e7f24b941c(left, right):
    return _equal_2e89a016242f63(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_94d057deab5fca(left._read(4), right._read(4)) and _equal_97ea5c2c70cb8d(left._read(5), right._read(5)) and _equal_789c2abe4fd50d(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_cf47aa713f0633(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_d4eec66fd519c5(left._read(10), right._read(10)) and _equal_d4eec66fd519c5(left._read(11), right._read(11)) and _equal_9ea4c5a67790dc(left._read(12), right._read(12)) and _equal_25eaeffadb79e2(left._read(13), right._read(13)) and _equal_cf47aa713f0633(left._read(14), right._read(14)) and _equal_cf47aa713f0633(left._read(15), right._read(15)) and _equal_cf47aa713f0633(left._read(16), right._read(16)) and _equal_25eaeffadb79e2(left._read(17), right._read(17)) and _equal_722c8d56560652(left._read(18), right._read(18))

def _zero_89de3fc5e1bac0():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_zero_cf47aa713f0633(), _zero_722c8d56560652())

def _copy_89de3fc5e1bac0(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_copy_cf47aa713f0633(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep))

def _store_89de3fc5e1bac0(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    return previous

def _equal_89de3fc5e1bac0(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1))

def _zero_b240268a73a4ff():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652())

def _copy_b240268a73a4ff(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep))

def _store_b240268a73a4ff(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    return previous

def _equal_b240268a73a4ff(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2))

def _zero_9d25841688b9ee():
    return None

def _copy_9d25841688b9ee(value, deep=False):
    return value

def _store_9d25841688b9ee(previous, value):
    return value

def _equal_9d25841688b9ee(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_651723e33faa4a():
    return None

def _copy_651723e33faa4a(value, deep=False):
    return value

def _store_651723e33faa4a(previous, value):
    return value

def _equal_651723e33faa4a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6a6f7f86e8a15c():
    return None

def _copy_6a6f7f86e8a15c(value, deep=False):
    return value

def _store_6a6f7f86e8a15c(previous, value):
    return value

def _equal_6a6f7f86e8a15c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a3171f24c2de0e():
    return None

def _copy_a3171f24c2de0e(value, deep=False):
    return value

def _store_a3171f24c2de0e(previous, value):
    return value

def _equal_a3171f24c2de0e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_90d1954fc21afd():
    return None

def _copy_90d1954fc21afd(value, deep=False):
    return value

def _store_90d1954fc21afd(previous, value):
    return value

def _equal_90d1954fc21afd(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_32eb68daff82c6():
    return None

def _copy_32eb68daff82c6(value, deep=False):
    return value

def _store_32eb68daff82c6(previous, value):
    return value

def _equal_32eb68daff82c6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_76f12d64a3ccce():
    return None

def _copy_76f12d64a3ccce(value, deep=False):
    return value

def _store_76f12d64a3ccce(previous, value):
    return value

def _equal_76f12d64a3ccce(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_cba8e0aaa70155():
    return None

def _copy_cba8e0aaa70155(value, deep=False):
    return value

def _store_cba8e0aaa70155(previous, value):
    return value

def _equal_cba8e0aaa70155(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c5bf2a83e3d390():
    return None

def _copy_c5bf2a83e3d390(value, deep=False):
    return value

def _store_c5bf2a83e3d390(previous, value):
    return value

def _equal_c5bf2a83e3d390(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_67e4d28a8adffe():
    return None

def _copy_67e4d28a8adffe(value, deep=False):
    return value

def _store_67e4d28a8adffe(previous, value):
    return value

def _equal_67e4d28a8adffe(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7151989bb41cfb():
    return None

def _copy_7151989bb41cfb(value, deep=False):
    return value

def _store_7151989bb41cfb(previous, value):
    return value

def _equal_7151989bb41cfb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8a9aaadacfd8e0():
    return None

def _copy_8a9aaadacfd8e0(value, deep=False):
    return value

def _store_8a9aaadacfd8e0(previous, value):
    return value

def _equal_8a9aaadacfd8e0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fc5c3c7f2e2445():
    return None

def _copy_fc5c3c7f2e2445(value, deep=False):
    return value

def _store_fc5c3c7f2e2445(previous, value):
    return value

def _equal_fc5c3c7f2e2445(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e57cb62bf5f942():
    return None

def _copy_e57cb62bf5f942(value, deep=False):
    return value

def _store_e57cb62bf5f942(previous, value):
    return value

def _equal_e57cb62bf5f942(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_803180653e93d5():
    return None

def _copy_803180653e93d5(value, deep=False):
    return value

def _store_803180653e93d5(previous, value):
    return value

def _equal_803180653e93d5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_db4fb8d6e37c5d():
    return None

def _copy_db4fb8d6e37c5d(value, deep=False):
    return value

def _store_db4fb8d6e37c5d(previous, value):
    return value

def _equal_db4fb8d6e37c5d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_01ef6fcdf74d97():
    return None

def _copy_01ef6fcdf74d97(value, deep=False):
    return value

def _store_01ef6fcdf74d97(previous, value):
    return value

def _equal_01ef6fcdf74d97(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_75995234d42b61():
    return None

def _copy_75995234d42b61(value, deep=False):
    return value

def _store_75995234d42b61(previous, value):
    return value

def _equal_75995234d42b61(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bd9bf67bc4363c():
    return None

def _copy_bd9bf67bc4363c(value, deep=False):
    return value

def _store_bd9bf67bc4363c(previous, value):
    return value

def _equal_bd9bf67bc4363c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f9adc43bc0c01c():
    return None

def _copy_f9adc43bc0c01c(value, deep=False):
    return value

def _store_f9adc43bc0c01c(previous, value):
    return value

def _equal_f9adc43bc0c01c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_83c659d2a79fdb():
    return None

def _copy_83c659d2a79fdb(value, deep=False):
    return value

def _store_83c659d2a79fdb(previous, value):
    return value

def _equal_83c659d2a79fdb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_edb6342dcecc44():
    return None

def _copy_edb6342dcecc44(value, deep=False):
    return value

def _store_edb6342dcecc44(previous, value):
    return value

def _equal_edb6342dcecc44(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1331cf6873bb9a():
    return None

def _copy_1331cf6873bb9a(value, deep=False):
    return value

def _store_1331cf6873bb9a(previous, value):
    return value

def _equal_1331cf6873bb9a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_da3d4d13303018():
    return None

def _copy_da3d4d13303018(value, deep=False):
    return value

def _store_da3d4d13303018(previous, value):
    return value

def _equal_da3d4d13303018(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fda48058d6d0e8():
    return None

def _copy_fda48058d6d0e8(value, deep=False):
    return value

def _store_fda48058d6d0e8(previous, value):
    return value

def _equal_fda48058d6d0e8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1228964c3a7dc7():
    return None

def _copy_1228964c3a7dc7(value, deep=False):
    return value

def _store_1228964c3a7dc7(previous, value):
    return value

def _equal_1228964c3a7dc7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d06e2d0bcb7c18():
    return None

def _copy_d06e2d0bcb7c18(value, deep=False):
    return value

def _store_d06e2d0bcb7c18(previous, value):
    return value

def _equal_d06e2d0bcb7c18(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_163718cd06c2e1():
    return None

def _copy_163718cd06c2e1(value, deep=False):
    return value

def _store_163718cd06c2e1(previous, value):
    return value

def _equal_163718cd06c2e1(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_da2384869cf0db():
    return None

def _copy_da2384869cf0db(value, deep=False):
    return value

def _store_da2384869cf0db(previous, value):
    return value

def _equal_da2384869cf0db(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_15fe35202fe457():
    return None

def _copy_15fe35202fe457(value, deep=False):
    return value

def _store_15fe35202fe457(previous, value):
    return value

def _equal_15fe35202fe457(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_299849373b80bb():
    return None

def _copy_299849373b80bb(value, deep=False):
    return value

def _store_299849373b80bb(previous, value):
    return value

def _equal_299849373b80bb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_474b9a2763946a():
    return None

def _copy_474b9a2763946a(value, deep=False):
    return value

def _store_474b9a2763946a(previous, value):
    return value

def _equal_474b9a2763946a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6bc9910e181f1c():
    return None

def _copy_6bc9910e181f1c(value, deep=False):
    return value

def _store_6bc9910e181f1c(previous, value):
    return value

def _equal_6bc9910e181f1c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1150e0ca726c9d():
    return None

def _copy_1150e0ca726c9d(value, deep=False):
    return value

def _store_1150e0ca726c9d(previous, value):
    return value

def _equal_1150e0ca726c9d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d342069ceb08bf():
    return None

def _copy_d342069ceb08bf(value, deep=False):
    return value

def _store_d342069ceb08bf(previous, value):
    return value

def _equal_d342069ceb08bf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f1ca25e7a6e0a6():
    return None

def _copy_f1ca25e7a6e0a6(value, deep=False):
    return value

def _store_f1ca25e7a6e0a6(previous, value):
    return value

def _equal_f1ca25e7a6e0a6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e62c292f220991():
    return None

def _copy_e62c292f220991(value, deep=False):
    return value

def _store_e62c292f220991(previous, value):
    return value

def _equal_e62c292f220991(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_870fcc7e178af6():
    return None

def _copy_870fcc7e178af6(value, deep=False):
    return value

def _store_870fcc7e178af6(previous, value):
    return value

def _equal_870fcc7e178af6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_99915e554a8b2d():
    return None

def _copy_99915e554a8b2d(value, deep=False):
    return value

def _store_99915e554a8b2d(previous, value):
    return value

def _equal_99915e554a8b2d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_be596f1864d39b():
    return None

def _copy_be596f1864d39b(value, deep=False):
    return value

def _store_be596f1864d39b(previous, value):
    return value

def _equal_be596f1864d39b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_290a81b0916fed():
    return None

def _copy_290a81b0916fed(value, deep=False):
    return value

def _store_290a81b0916fed(previous, value):
    return value

def _equal_290a81b0916fed(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f2f00db82a41ab():
    return None

def _copy_f2f00db82a41ab(value, deep=False):
    return value

def _store_f2f00db82a41ab(previous, value):
    return value

def _equal_f2f00db82a41ab(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_610c774f96af8c():
    return None

def _copy_610c774f96af8c(value, deep=False):
    return value

def _store_610c774f96af8c(previous, value):
    return value

def _equal_610c774f96af8c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_32d72f07c54f67():
    return None

def _copy_32d72f07c54f67(value, deep=False):
    return value

def _store_32d72f07c54f67(previous, value):
    return value

def _equal_32d72f07c54f67(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5c6b02d3f12fa9():
    return None

def _copy_5c6b02d3f12fa9(value, deep=False):
    return value

def _store_5c6b02d3f12fa9(previous, value):
    return value

def _equal_5c6b02d3f12fa9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e2b4d4fa1c7a00():
    return None

def _copy_e2b4d4fa1c7a00(value, deep=False):
    return value

def _store_e2b4d4fa1c7a00(previous, value):
    return value

def _equal_e2b4d4fa1c7a00(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5fce046e5e7ee5():
    return None

def _copy_5fce046e5e7ee5(value, deep=False):
    return value

def _store_5fce046e5e7ee5(previous, value):
    return value

def _equal_5fce046e5e7ee5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6594d632575f7a():
    return None

def _copy_6594d632575f7a(value, deep=False):
    return value

def _store_6594d632575f7a(previous, value):
    return value

def _equal_6594d632575f7a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1066845fa3202e():
    return None

def _copy_1066845fa3202e(value, deep=False):
    return value

def _store_1066845fa3202e(previous, value):
    return value

def _equal_1066845fa3202e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e8232961b6b850():
    return None

def _copy_e8232961b6b850(value, deep=False):
    return value

def _store_e8232961b6b850(previous, value):
    return value

def _equal_e8232961b6b850(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f13034590e9307():
    return None

def _copy_f13034590e9307(value, deep=False):
    return value

def _store_f13034590e9307(previous, value):
    return value

def _equal_f13034590e9307(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d4eec66fd519c5():
    return None

def _copy_d4eec66fd519c5(value, deep=False):
    return value

def _store_d4eec66fd519c5(previous, value):
    return value

def _equal_d4eec66fd519c5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2e89a016242f63():
    return None

def _copy_2e89a016242f63(value, deep=False):
    return value

def _store_2e89a016242f63(previous, value):
    return value

def _equal_2e89a016242f63(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9ea4c5a67790dc():
    return None

def _copy_9ea4c5a67790dc(value, deep=False):
    return value

def _store_9ea4c5a67790dc(previous, value):
    return value

def _equal_9ea4c5a67790dc(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a6c453af4b1e8d():
    return None

def _copy_a6c453af4b1e8d(value, deep=False):
    return value

def _store_a6c453af4b1e8d(previous, value):
    return value

def _equal_a6c453af4b1e8d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_59d4c2d33ff47b():
    return _Vector([], 0)

def _copy_59d4c2d33ff47b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_25eaeffadb79e2(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_59d4c2d33ff47b(previous, value):
    return value

def _equal_59d4c2d33ff47b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_25eaeffadb79e2(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8368d0f8083d83():
    return _Vector([], 0)

def _copy_8368d0f8083d83(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c4c6dfa582008f(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8368d0f8083d83(previous, value):
    return value

def _equal_8368d0f8083d83(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c4c6dfa582008f(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_574398f298222d():
    return _Vector([], 0)

def _copy_574398f298222d(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_f902fbded23d74(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_574398f298222d(previous, value):
    return value

def _equal_574398f298222d(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_f902fbded23d74(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_97e21b7ad594c7():
    return _Vector([], 0)

def _copy_97e21b7ad594c7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_722c8d56560652(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_97e21b7ad594c7(previous, value):
    return value

def _equal_97e21b7ad594c7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_722c8d56560652(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_3a524a0f39b952():
    return _Vector([], 0)

def _copy_3a524a0f39b952(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_f5aea813c72cd8(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_3a524a0f39b952(previous, value):
    return value

def _equal_3a524a0f39b952(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_f5aea813c72cd8(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_e2759b90c13537():
    return _Vector([], 0)

def _copy_e2759b90c13537(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_cf47aa713f0633(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_e2759b90c13537(previous, value):
    return value

def _equal_e2759b90c13537(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_cf47aa713f0633(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_93664b8cde1687():
    return _Vector([], 0)

def _copy_93664b8cde1687(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_95241f816b2f68(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_93664b8cde1687(previous, value):
    return value

def _equal_93664b8cde1687(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_95241f816b2f68(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_daaa2d225cab12():
    return _Vector([], 0)

def _copy_daaa2d225cab12(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_97ea5c2c70cb8d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_daaa2d225cab12(previous, value):
    return value

def _equal_daaa2d225cab12(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_97ea5c2c70cb8d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a401b65937f0b7():
    return _Vector([], 0)

def _copy_a401b65937f0b7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_651723e33faa4a(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a401b65937f0b7(previous, value):
    return value

def _equal_a401b65937f0b7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_651723e33faa4a(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_93651264cc7260():
    return _Vector([], 0)

def _copy_93651264cc7260(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_6a6f7f86e8a15c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_93651264cc7260(previous, value):
    return value

def _equal_93651264cc7260(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_6a6f7f86e8a15c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a035169fe3dd77():
    return _Vector([], 0)

def _copy_a035169fe3dd77(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_32eb68daff82c6(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a035169fe3dd77(previous, value):
    return value

def _equal_a035169fe3dd77(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_32eb68daff82c6(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_4361d8b96b0a5b():
    return _Vector([], 0)

def _copy_4361d8b96b0a5b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_cba8e0aaa70155(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_4361d8b96b0a5b(previous, value):
    return value

def _equal_4361d8b96b0a5b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_cba8e0aaa70155(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_379703423b84f8():
    return _Vector([], 0)

def _copy_379703423b84f8(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_bd9bf67bc4363c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_379703423b84f8(previous, value):
    return value

def _equal_379703423b84f8(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_bd9bf67bc4363c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_48df5c57a26e46():
    return _Vector([], 0)

def _copy_48df5c57a26e46(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_fda48058d6d0e8(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_48df5c57a26e46(previous, value):
    return value

def _equal_48df5c57a26e46(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_fda48058d6d0e8(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_6b387514355940():
    return _Vector([], 0)

def _copy_6b387514355940(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_163718cd06c2e1(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_6b387514355940(previous, value):
    return value

def _equal_6b387514355940(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_163718cd06c2e1(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_014f3356ddbb5f():
    return _Vector([], 0)

def _copy_014f3356ddbb5f(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_da2384869cf0db(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_014f3356ddbb5f(previous, value):
    return value

def _equal_014f3356ddbb5f(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_da2384869cf0db(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_54c4fcc1324936():
    return _Vector([], 0)

def _copy_54c4fcc1324936(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_299849373b80bb(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_54c4fcc1324936(previous, value):
    return value

def _equal_54c4fcc1324936(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_299849373b80bb(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_6ec38f672425a8():
    return _Vector([], 0)

def _copy_6ec38f672425a8(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_474b9a2763946a(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_6ec38f672425a8(previous, value):
    return value

def _equal_6ec38f672425a8(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_474b9a2763946a(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_e9c7469d5817ca():
    return _Vector([], 0)

def _copy_e9c7469d5817ca(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_6bc9910e181f1c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_e9c7469d5817ca(previous, value):
    return value

def _equal_e9c7469d5817ca(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_6bc9910e181f1c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_075c5209b3598e():
    return _Vector([], 0)

def _copy_075c5209b3598e(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1150e0ca726c9d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_075c5209b3598e(previous, value):
    return value

def _equal_075c5209b3598e(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1150e0ca726c9d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_12f6919229f4c1():
    return _Vector([], 0)

def _copy_12f6919229f4c1(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_be596f1864d39b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_12f6919229f4c1(previous, value):
    return value

def _equal_12f6919229f4c1(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_be596f1864d39b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_919629444f8002():
    return None

def _copy_919629444f8002(value, deep=False):
    return value

def _store_919629444f8002(previous, value):
    return value

def _equal_919629444f8002(left, right):
    return left == right

def _zero_4bba190d28f197():
    return None

def _copy_4bba190d28f197(value, deep=False):
    return value

def _store_4bba190d28f197(previous, value):
    return value

def _equal_4bba190d28f197(left, right):
    return left == right
