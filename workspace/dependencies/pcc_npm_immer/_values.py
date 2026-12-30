from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
from pcc_npm_immer.units.dist.immer_de4d652390 import types as unit_d260231fba5c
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

def _zero_c1d32f4f198340():
    return unit_d260231fba5c.Type____npm_cache_packages_77ff974cddf37ce0f2_8854e9b493._empty_0

def _copy_c1d32f4f198340(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c1d32f4f198340(value, operands):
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

def _store_c1d32f4f198340(previous, value):
    return value

def _equal_c1d32f4f198340(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5f8a7c849bfe08():
    return unit_d260231fba5c.Type____npm_cache_packages_77ff974cddf37ce0f2_1483ef0bf8._empty_0

def _copy_5f8a7c849bfe08(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5f8a7c849bfe08(value, operands):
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

def _store_5f8a7c849bfe08(previous, value):
    return value

def _equal_5f8a7c849bfe08(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_34ed3410df27d4():
    return unit_d260231fba5c.Type____npm_cache_packages_77ff974cddf37ce0f2_aa877a37fb._empty_0

def _copy_34ed3410df27d4(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_34ed3410df27d4(value, operands):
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

def _store_34ed3410df27d4(previous, value):
    return value

def _equal_34ed3410df27d4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_eb1f13cf014b09():
    return unit_d260231fba5c.Type____npm_cache_packages_77ff974cddf37ce0f2_93d57fcfbd._empty_0

def _copy_eb1f13cf014b09(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_eb1f13cf014b09(value, operands):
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

def _store_eb1f13cf014b09(previous, value):
    return value

def _equal_eb1f13cf014b09(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1534dcc41f8ea4():
    return unit_d260231fba5c.Type____npm_cache_packages_77ff974cddf37ce0f2_2cbcde3e09._empty_0

def _copy_1534dcc41f8ea4(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1534dcc41f8ea4(value, operands):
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

def _store_1534dcc41f8ea4(previous, value):
    return value

def _equal_1534dcc41f8ea4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a682d6cd6e3fc3():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd._empty_0

def _copy_a682d6cd6e3fc3(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a682d6cd6e3fc3(value, operands):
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

def _store_a682d6cd6e3fc3(previous, value):
    return value

def _equal_a682d6cd6e3fc3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_f170232bf178d6():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, [])

def _copy_f170232bf178d6(value, deep=False):
    if value.tag == 0:
        return value
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, [_Cell(_copy_3621e05e027233(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, [_Cell(_copy_c6ebd5bb45e029(value.cells[0].get(), deep))])
    if value.tag == 3:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, [_Cell(_copy_46b0d2e63ed320(value.cells[0].get(), deep)), _Cell(_copy_d342069ceb08bf(value.cells[1].get(), deep)), _Cell(_copy_a4d77831b1328e(value.cells[2].get(), deep))])
    if value.tag == 4:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_a80d49f985c1c7(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(6, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep)), _Cell(_copy_e18b50ad06c684(value.cells[1].get(), deep)), _Cell(_copy_46b0d2e63ed320(value.cells[2].get(), deep))])
    if value.tag == 7:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep))])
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
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep))])
    if value.tag == 10:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 11:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(11, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_a05c75e46417b9(value.cells[1].get(), deep)), _Cell(_copy_e18b50ad06c684(value.cells[2].get(), deep))])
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
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, [_Cell(_copy_4aea1976960181(value.cells[0].get(), deep))])
    if value.tag == 15:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(15, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_e18b50ad06c684(value.cells[3].get(), deep))])
    if value.tag == 16:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, [_Cell(_copy_44d6e5d0080af4(value.cells[0].get(), deep)), _Cell(_copy_250a8bfd9d5c88(value.cells[1].get(), deep)), _Cell(_copy_22dd1cf1a5b2a5(value.cells[2].get(), deep)), _Cell(_copy_141885695f4d02(value.cells[3].get(), deep)), _Cell(_copy_2bdf0ed13e6b6a(value.cells[4].get(), deep))])
    if value.tag == 17:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, [_Cell(_copy_d0f4dbf7bdebd8(value.cells[0].get(), deep))])
    if value.tag == 18:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, [_Cell(_copy_d0f4dbf7bdebd8(value.cells[0].get(), deep))])
    if value.tag == 19:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, [_Cell(_copy_58fec3ae6561e1(value.cells[0].get(), deep))])
    if value.tag == 20:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, [_Cell(_copy_58fec3ae6561e1(value.cells[0].get(), deep))])
    if value.tag == 21:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep))])
    if value.tag == 22:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(22, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_66d27c86a963d0(value.cells[2].get(), deep))])
    if value.tag == 23:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, [_Cell(_copy_d09874aba3b86e(value.cells[0].get(), deep))])
    if value.tag == 24:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, [_Cell(_copy_67932d7c1927b7(value.cells[0].get(), deep))])
    if value.tag == 25:
        return value
    if value.tag == 26:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, [_Cell(_copy_597fa247313ac7(value.cells[0].get(), deep))])
    if value.tag == 27:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, [_Cell(_copy_64506c345e6a45(value.cells[0].get(), deep))])
    if value.tag == 28:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, [_Cell(_copy_14c017d1e02b81(value.cells[0].get(), deep))])
    if value.tag == 29:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, [_Cell(_copy_852028d53136f7(value.cells[0].get(), deep))])
    if value.tag == 30:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, [_Cell(_copy_27277b90e56328(value.cells[0].get(), deep)), _Cell(_copy_e73a625f139767(value.cells[1].get(), deep))])
    if value.tag == 31:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, [_Cell(_copy_404adf8866b4e6(value.cells[0].get(), deep))])
    if value.tag == 32:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(), payload[5].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[3].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[4].get(), deep)), _Cell(_copy_46b0d2e63ed320(value.cells[5].get(), deep))])
    if value.tag == 33:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, [_Cell(_copy_864ec40c404f96(value.cells[0].get(), deep))])
    if value.tag == 34:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, [_Cell(_copy_e76c9df5bbe4a7(value.cells[0].get(), deep))])
    if value.tag == 35:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [_Cell(_copy_4aea1976960181(value.cells[0].get(), deep)), _Cell(_copy_dd13e61ea76522(value.cells[1].get(), deep))])
    if value.tag == 36:
        return value
    if value.tag == 37:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f170232bf178d6(value, operands):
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
    retained = _copy_f170232bf178d6(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_f170232bf178d6(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_3621e05e027233(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_c6ebd5bb45e029(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_46b0d2e63ed320(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d342069ceb08bf(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_a4d77831b1328e(previous.cells[2].value, values[2])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_67932d7c1927b7(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_a80d49f985c1c7(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 6:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_e18b50ad06c684(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_46b0d2e63ed320(previous.cells[2].value, values[2])
        return previous
    if value.tag == 7:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_67932d7c1927b7(previous.cells[1].value, values[1])
        return previous
    if value.tag == 8:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        return previous
    if value.tag == 9:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_67932d7c1927b7(previous.cells[1].value, values[1])
        return previous
    if value.tag == 10:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_67932d7c1927b7(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_67932d7c1927b7(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 11:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_a05c75e46417b9(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_e18b50ad06c684(previous.cells[2].value, values[2])
        return previous
    if value.tag == 12:
        return previous
    if value.tag == 13:
        return previous
    if value.tag == 14:
        previous.cells[0].value = _store_4aea1976960181(previous.cells[0].value, values[0])
        return previous
    if value.tag == 15:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_25eaeffadb79e2(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_e18b50ad06c684(previous.cells[3].value, values[3])
        return previous
    if value.tag == 16:
        previous.cells[0].value = _store_44d6e5d0080af4(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_250a8bfd9d5c88(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_22dd1cf1a5b2a5(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_141885695f4d02(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_2bdf0ed13e6b6a(previous.cells[4].value, values[4])
        return previous
    if value.tag == 17:
        previous.cells[0].value = _store_d0f4dbf7bdebd8(previous.cells[0].value, values[0])
        return previous
    if value.tag == 18:
        previous.cells[0].value = _store_d0f4dbf7bdebd8(previous.cells[0].value, values[0])
        return previous
    if value.tag == 19:
        previous.cells[0].value = _store_58fec3ae6561e1(previous.cells[0].value, values[0])
        return previous
    if value.tag == 20:
        previous.cells[0].value = _store_58fec3ae6561e1(previous.cells[0].value, values[0])
        return previous
    if value.tag == 21:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        return previous
    if value.tag == 22:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_66d27c86a963d0(previous.cells[2].value, values[2])
        return previous
    if value.tag == 23:
        previous.cells[0].value = _store_d09874aba3b86e(previous.cells[0].value, values[0])
        return previous
    if value.tag == 24:
        previous.cells[0].value = _store_67932d7c1927b7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 25:
        return previous
    if value.tag == 26:
        previous.cells[0].value = _store_597fa247313ac7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 27:
        previous.cells[0].value = _store_64506c345e6a45(previous.cells[0].value, values[0])
        return previous
    if value.tag == 28:
        previous.cells[0].value = _store_14c017d1e02b81(previous.cells[0].value, values[0])
        return previous
    if value.tag == 29:
        previous.cells[0].value = _store_852028d53136f7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 30:
        previous.cells[0].value = _store_27277b90e56328(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_e73a625f139767(previous.cells[1].value, values[1])
        return previous
    if value.tag == 31:
        previous.cells[0].value = _store_404adf8866b4e6(previous.cells[0].value, values[0])
        return previous
    if value.tag == 32:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_f1ca25e7a6e0a6(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_25eaeffadb79e2(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_f1ca25e7a6e0a6(previous.cells[4].value, values[4])
        previous.cells[5].value = _store_46b0d2e63ed320(previous.cells[5].value, values[5])
        return previous
    if value.tag == 33:
        previous.cells[0].value = _store_864ec40c404f96(previous.cells[0].value, values[0])
        return previous
    if value.tag == 34:
        previous.cells[0].value = _store_e76c9df5bbe4a7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 35:
        previous.cells[0].value = _store_4aea1976960181(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_dd13e61ea76522(previous.cells[1].value, values[1])
        return previous
    if value.tag == 36:
        return previous
    if value.tag == 37:
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_f170232bf178d6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_3621e05e027233(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_c6ebd5bb45e029(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_46b0d2e63ed320(left.cells[0].get(), right.cells[0].get()) and _equal_d342069ceb08bf(left.cells[1].get(), right.cells[1].get()) and _equal_a4d77831b1328e(left.cells[2].get(), right.cells[2].get())
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_67932d7c1927b7(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_a80d49f985c1c7(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 6:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get()) and _equal_e18b50ad06c684(left.cells[1].get(), right.cells[1].get()) and _equal_46b0d2e63ed320(left.cells[2].get(), right.cells[2].get())
    if left.tag == 7:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_67932d7c1927b7(left.cells[1].get(), right.cells[1].get())
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get())
    if left.tag == 9:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_67932d7c1927b7(left.cells[1].get(), right.cells[1].get())
    if left.tag == 10:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_67932d7c1927b7(left.cells[1].get(), right.cells[1].get()) and _equal_67932d7c1927b7(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 11:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_a05c75e46417b9(left.cells[1].get(), right.cells[1].get()) and _equal_e18b50ad06c684(left.cells[2].get(), right.cells[2].get())
    if left.tag == 12:
        return True
    if left.tag == 13:
        return True
    if left.tag == 14:
        return _equal_4aea1976960181(left.cells[0].get(), right.cells[0].get())
    if left.tag == 15:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_25eaeffadb79e2(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_e18b50ad06c684(left.cells[3].get(), right.cells[3].get())
    if left.tag == 16:
        return _equal_44d6e5d0080af4(left.cells[0].get(), right.cells[0].get()) and _equal_250a8bfd9d5c88(left.cells[1].get(), right.cells[1].get()) and _equal_22dd1cf1a5b2a5(left.cells[2].get(), right.cells[2].get()) and _equal_141885695f4d02(left.cells[3].get(), right.cells[3].get()) and _equal_2bdf0ed13e6b6a(left.cells[4].get(), right.cells[4].get())
    if left.tag == 17:
        return _equal_d0f4dbf7bdebd8(left.cells[0].get(), right.cells[0].get())
    if left.tag == 18:
        return _equal_d0f4dbf7bdebd8(left.cells[0].get(), right.cells[0].get())
    if left.tag == 19:
        return _equal_58fec3ae6561e1(left.cells[0].get(), right.cells[0].get())
    if left.tag == 20:
        return _equal_58fec3ae6561e1(left.cells[0].get(), right.cells[0].get())
    if left.tag == 21:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get())
    if left.tag == 22:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_66d27c86a963d0(left.cells[2].get(), right.cells[2].get())
    if left.tag == 23:
        return _equal_d09874aba3b86e(left.cells[0].get(), right.cells[0].get())
    if left.tag == 24:
        return _equal_67932d7c1927b7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 25:
        return True
    if left.tag == 26:
        return _equal_597fa247313ac7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 27:
        return _equal_64506c345e6a45(left.cells[0].get(), right.cells[0].get())
    if left.tag == 28:
        return _equal_14c017d1e02b81(left.cells[0].get(), right.cells[0].get())
    if left.tag == 29:
        return _equal_852028d53136f7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 30:
        return _equal_27277b90e56328(left.cells[0].get(), right.cells[0].get()) and _equal_e73a625f139767(left.cells[1].get(), right.cells[1].get())
    if left.tag == 31:
        return _equal_404adf8866b4e6(left.cells[0].get(), right.cells[0].get())
    if left.tag == 32:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_f1ca25e7a6e0a6(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_25eaeffadb79e2(left.cells[3].get(), right.cells[3].get()) and _equal_f1ca25e7a6e0a6(left.cells[4].get(), right.cells[4].get()) and _equal_46b0d2e63ed320(left.cells[5].get(), right.cells[5].get())
    if left.tag == 33:
        return _equal_864ec40c404f96(left.cells[0].get(), right.cells[0].get())
    if left.tag == 34:
        return _equal_e76c9df5bbe4a7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 35:
        return _equal_4aea1976960181(left.cells[0].get(), right.cells[0].get()) and _equal_dd13e61ea76522(left.cells[1].get(), right.cells[1].get())
    if left.tag == 36:
        return True
    if left.tag == 37:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dd13e61ea76522():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0

def _copy_dd13e61ea76522(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(1, [_Cell(_copy_e290f51511bbcd(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dd13e61ea76522(value, operands):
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

def _store_dd13e61ea76522(previous, value):
    return value

def _equal_dd13e61ea76522(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_e290f51511bbcd(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_e18b50ad06c684():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0

def _copy_e18b50ad06c684(value, deep=False):
    if not deep:
        return value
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
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(6, [_Cell(_copy_6452d6f697a666(value.cells[0].get(), deep))])
    if value.tag == 7:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, [_Cell(_copy_de879ed23c0f1c(value.cells[0].get(), deep))])
    if value.tag == 8:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e18b50ad06c684(value, operands):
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

def _store_e18b50ad06c684(previous, value):
    return value

def _equal_e18b50ad06c684(left, right):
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
        return _equal_6452d6f697a666(left._read(0), right._read(0))
    if left.tag == 7:
        return _equal_de879ed23c0f1c(left._read(0), right._read(0))
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_6bad7628d9e983():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0

def _copy_6bad7628d9e983(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6bad7628d9e983(value, operands):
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

def _store_6bad7628d9e983(previous, value):
    return value

def _equal_6bad7628d9e983(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_45c604a1f57700():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, [_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_d1bba3764bf7b2())])

def _copy_45c604a1f57700(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_d1bba3764bf7b2(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(1, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[2].get(), deep)), _Cell(_copy_937f2fd751f955(value.cells[3].get(), deep))])
    if value.tag == 2:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(2, [_Cell(_copy_937f2fd751f955(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(3, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_937f2fd751f955(value.cells[1].get(), deep))])
    if value.tag == 4:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(4, [_Cell(_copy_36db047ce8050f(value.cells[0].get(), deep)), _Cell(_copy_145470c8a2decb(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_45c604a1f57700(value, operands):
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

def _store_45c604a1f57700(previous, value):
    return value

def _equal_45c604a1f57700(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_d1bba3764bf7b2(left._read(1), right._read(1))
    if left.tag == 1:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_937f2fd751f955(left._read(3), right._read(3))
    if left.tag == 2:
        return _equal_937f2fd751f955(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_937f2fd751f955(left._read(1), right._read(1))
    if left.tag == 4:
        return _equal_36db047ce8050f(left._read(0), right._read(0)) and _equal_145470c8a2decb(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_cf47aa713f0633():
    return 0.0

def _copy_cf47aa713f0633(value, deep=False):
    return value

def _store_cf47aa713f0633(previous, value):
    return value

def _equal_cf47aa713f0633(left, right):
    return left == right

def _zero_141885695f4d02():
    return None

def _copy_141885695f4d02(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_141885695f4d02(previous, value):
    return value

def _equal_141885695f4d02(left, right):
    return left == right

def _zero_e290f51511bbcd():
    return None

def _copy_e290f51511bbcd(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_e290f51511bbcd(previous, value):
    return value

def _equal_e290f51511bbcd(left, right):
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

def _zero_145470c8a2decb():
    return None

def _copy_145470c8a2decb(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_145470c8a2decb(previous, value):
    return value

def _equal_145470c8a2decb(left, right):
    return left == right

def _zero_bc061e33838cd3():
    return None

def _copy_bc061e33838cd3(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_bc061e33838cd3(previous, value):
    return value

def _equal_bc061e33838cd3(left, right):
    return left == right

def _zero_937f2fd751f955():
    return None

def _copy_937f2fd751f955(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_937f2fd751f955(previous, value):
    return value

def _equal_937f2fd751f955(left, right):
    return left == right

def _zero_3bb0e34936d110():
    return None

def _copy_3bb0e34936d110(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3bb0e34936d110(previous, value):
    return value

def _equal_3bb0e34936d110(left, right):
    return left == right

def _zero_2f38a1772621f1():
    return None

def _copy_2f38a1772621f1(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_2f38a1772621f1(previous, value):
    return value

def _equal_2f38a1772621f1(left, right):
    return left == right

def _zero_d7ce7730bc1402():
    return None

def _copy_d7ce7730bc1402(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_d7ce7730bc1402(previous, value):
    return value

def _equal_d7ce7730bc1402(left, right):
    return left == right

def _zero_2bdf0ed13e6b6a():
    return None

def _copy_2bdf0ed13e6b6a(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_2bdf0ed13e6b6a(previous, value):
    return value

def _equal_2bdf0ed13e6b6a(left, right):
    return left == right

def _zero_a80d49f985c1c7():
    return None

def _copy_a80d49f985c1c7(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_a80d49f985c1c7(previous, value):
    return value

def _equal_a80d49f985c1c7(left, right):
    return left == right

def _zero_250a8bfd9d5c88():
    return None

def _copy_250a8bfd9d5c88(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_250a8bfd9d5c88(previous, value):
    return value

def _equal_250a8bfd9d5c88(left, right):
    return left == right

def _zero_a05c75e46417b9():
    return None

def _copy_a05c75e46417b9(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_a05c75e46417b9(previous, value):
    return value

def _equal_a05c75e46417b9(left, right):
    return left == right

def _zero_67932d7c1927b7():
    return None

def _copy_67932d7c1927b7(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_67932d7c1927b7(previous, value):
    return value

def _equal_67932d7c1927b7(left, right):
    return left == right

def _zero_22dd1cf1a5b2a5():
    return None

def _copy_22dd1cf1a5b2a5(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_22dd1cf1a5b2a5(previous, value):
    return value

def _equal_22dd1cf1a5b2a5(left, right):
    return left == right

def _zero_4aea1976960181():
    return None

def _copy_4aea1976960181(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_4aea1976960181(previous, value):
    return value

def _equal_4aea1976960181(left, right):
    return left == right

def _zero_44d6e5d0080af4():
    return None

def _copy_44d6e5d0080af4(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_44d6e5d0080af4(previous, value):
    return value

def _equal_44d6e5d0080af4(left, right):
    return left == right

def _zero_581dfafa0f836b():
    return None

def _copy_581dfafa0f836b(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_581dfafa0f836b(previous, value):
    return value

def _equal_581dfafa0f836b(left, right):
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

def _zero_e4608c465bfb12():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_e4608c465bfb12(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_copy_e18b50ad06c684(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep))

def _store_e4608c465bfb12(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_e4608c465bfb12(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3))

def _zero_edc8d8aa72add9():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(_zero_46b0d2e63ed320(), _zero_46b0d2e63ed320(), _zero_d342069ceb08bf(), _zero_cf47aa713f0633(), _zero_a682d6cd6e3fc3())

def _copy_edc8d8aa72add9(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(_copy_46b0d2e63ed320(value._read(0), deep), _copy_46b0d2e63ed320(value._read(1), deep), _copy_d342069ceb08bf(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_a682d6cd6e3fc3(value._read(4), deep))

def _store_edc8d8aa72add9(previous, value):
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
    previous._write(4, _store_a682d6cd6e3fc3(previous._peek(4), field4))
    return previous

def _equal_edc8d8aa72add9(left, right):
    return _equal_46b0d2e63ed320(left._read(0), right._read(0)) and _equal_46b0d2e63ed320(left._read(1), right._read(1)) and _equal_d342069ceb08bf(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_a682d6cd6e3fc3(left._read(4), right._read(4))

def _zero_3e159b032183b0():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(_zero_c4c6dfa582008f(), _zero_145470c8a2decb(), _zero_4aea1976960181(), _zero_25eaeffadb79e2())

def _copy_3e159b032183b0(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(_copy_c4c6dfa582008f(value._read(0), deep), _copy_145470c8a2decb(value._read(1), deep), _copy_4aea1976960181(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_3e159b032183b0(previous, value):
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

def _equal_3e159b032183b0(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_145470c8a2decb(left._read(1), right._read(1)) and _equal_4aea1976960181(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_77de80d7d1141a():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_77de80d7d1141a(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_77de80d7d1141a(previous, value):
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

def _equal_77de80d7d1141a(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_b31b277a222b7c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(_zero_e18b50ad06c684(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_b31b277a222b7c(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(_copy_e18b50ad06c684(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_b31b277a222b7c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_b31b277a222b7c(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_5198dbacf06232():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320(_zero_be596f1864d39b(), _zero_e18b50ad06c684())

def _copy_5198dbacf06232(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320(_copy_be596f1864d39b(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep))

def _store_5198dbacf06232(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    return previous

def _equal_5198dbacf06232(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1))

def _zero_687165ac2e1df0():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24(_zero_e76c9df5bbe4a7(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_687165ac2e1df0(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24(_copy_e76c9df5bbe4a7(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_687165ac2e1df0(previous, value):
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

def _equal_687165ac2e1df0(left, right):
    return _equal_e76c9df5bbe4a7(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_973fa7c102d29d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(_zero_cf47aa713f0633())

def _copy_973fa7c102d29d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(_copy_cf47aa713f0633(value._read(0), deep))

def _store_973fa7c102d29d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_973fa7c102d29d(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_2cd9063b8aa915():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(_zero_e18b50ad06c684(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_2cd9063b8aa915(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(_copy_e18b50ad06c684(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_2cd9063b8aa915(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_2cd9063b8aa915(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_d4e7a4f17710ba():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(_zero_e18b50ad06c684(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_e18b50ad06c684())

def _copy_d4e7a4f17710ba(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(_copy_e18b50ad06c684(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep))

def _store_d4e7a4f17710ba(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_e18b50ad06c684(previous._peek(3), field3))
    return previous

def _equal_d4e7a4f17710ba(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3))

def _zero_e7e06d6c6bb3e9():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2())

def _copy_e7e06d6c6bb3e9(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_e7e06d6c6bb3e9(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_e7e06d6c6bb3e9(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_988beb5be3ff3d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(_zero_f1ca25e7a6e0a6(), _zero_a6c453af4b1e8d())

def _copy_988beb5be3ff3d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(_copy_f1ca25e7a6e0a6(value._read(0), deep), _copy_a6c453af4b1e8d(value._read(1), deep))

def _store_988beb5be3ff3d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_988beb5be3ff3d(left, right):
    return _equal_f1ca25e7a6e0a6(left._read(0), right._read(0)) and _equal_a6c453af4b1e8d(left._read(1), right._read(1))

def _zero_85324b403b0425():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(_zero_c4c6dfa582008f(), _zero_145470c8a2decb(), _zero_9ac46bd487e389())

def _copy_85324b403b0425(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(_copy_c4c6dfa582008f(value._read(0), deep), _copy_145470c8a2decb(value._read(1), deep), _copy_9ac46bd487e389(value._read(2), deep))

def _store_85324b403b0425(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_85324b403b0425(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_145470c8a2decb(left._read(1), right._read(1)) and _equal_9ac46bd487e389(left._read(2), right._read(2))

def _zero_e924c50606b8c7():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_bdd9f7ddc394c0(), _zero_6bad7628d9e983(), _zero_cf47aa713f0633(), _zero_f170232bf178d6(), _zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_f1ca25e7a6e0a6(), _zero_46b0d2e63ed320())

def _copy_e924c50606b8c7(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_copy_e18b50ad06c684(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_bdd9f7ddc394c0(value._read(3), deep), _copy_6bad7628d9e983(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep), _copy_f170232bf178d6(value._read(6), deep), _copy_e18b50ad06c684(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep), _copy_25eaeffadb79e2(value._read(10), deep), _copy_c4c6dfa582008f(value._read(11), deep), _copy_f1ca25e7a6e0a6(value._read(12), deep), _copy_46b0d2e63ed320(value._read(13), deep))

def _store_e924c50606b8c7(previous, value):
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
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_6bad7628d9e983(previous._peek(4), field4))
    previous._write(5, field5)
    previous._write(6, _store_f170232bf178d6(previous._peek(6), field6))
    previous._write(7, _store_e18b50ad06c684(previous._peek(7), field7))
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    return previous

def _equal_e924c50606b8c7(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_bdd9f7ddc394c0(left._read(3), right._read(3)) and _equal_6bad7628d9e983(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5)) and _equal_f170232bf178d6(left._read(6), right._read(6)) and _equal_e18b50ad06c684(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9)) and _equal_25eaeffadb79e2(left._read(10), right._read(10)) and _equal_c4c6dfa582008f(left._read(11), right._read(11)) and _equal_f1ca25e7a6e0a6(left._read(12), right._read(12)) and _equal_46b0d2e63ed320(left._read(13), right._read(13))

def _zero_a82cfa0adc0240():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(_zero_cf47aa713f0633(), _zero_e18b50ad06c684(), _zero_f2f00db82a41ab(), _zero_f2f00db82a41ab(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633())

def _copy_a82cfa0adc0240(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(_copy_cf47aa713f0633(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_f2f00db82a41ab(value._read(2), deep), _copy_f2f00db82a41ab(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep))

def _store_a82cfa0adc0240(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_a82cfa0adc0240(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_f2f00db82a41ab(left._read(2), right._read(2)) and _equal_f2f00db82a41ab(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5))

def _zero_29fbc6a6a401e8():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_29fbc6a6a401e8(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_29fbc6a6a401e8(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_29fbc6a6a401e8(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_161d63f911d88b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_161d63f911d88b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_161d63f911d88b(previous, value):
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

def _equal_161d63f911d88b(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_c6e63f4b7182f9():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(_zero_472e7f17ffd688(), _zero_9490195b316401())

def _copy_c6e63f4b7182f9(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(_copy_472e7f17ffd688(value._read(0), deep), _copy_9490195b316401(value._read(1), deep))

def _store_c6e63f4b7182f9(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_c6e63f4b7182f9(left, right):
    return _equal_472e7f17ffd688(left._read(0), right._read(0)) and _equal_9490195b316401(left._read(1), right._read(1))

def _zero_9e6e731cc41628():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_9e6e731cc41628(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_9e6e731cc41628(previous, value):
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
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, _store_e18b50ad06c684(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    return previous

def _equal_9e6e731cc41628(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_d701a2c1c26064():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(_zero_be596f1864d39b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6())

def _copy_d701a2c1c26064(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(_copy_be596f1864d39b(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_f1ca25e7a6e0a6(value._read(6), deep))

def _store_d701a2c1c26064(previous, value):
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

def _equal_d701a2c1c26064(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_f1ca25e7a6e0a6(left._read(6), right._read(6))

def _zero_391112fe7034da():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_zero_36db047ce8050f(), _zero_c4c6dfa582008f(), _zero_145470c8a2decb(), _zero_9ac46bd487e389())

def _copy_391112fe7034da(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_copy_36db047ce8050f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_145470c8a2decb(value._read(2), deep), _copy_9ac46bd487e389(value._read(3), deep))

def _store_391112fe7034da(previous, value):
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

def _equal_391112fe7034da(left, right):
    return _equal_36db047ce8050f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_145470c8a2decb(left._read(2), right._read(2)) and _equal_9ac46bd487e389(left._read(3), right._read(3))

def _zero_544eeea8188b56():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_937f2fd751f955())

def _copy_544eeea8188b56(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_937f2fd751f955(value._read(2), deep))

def _store_544eeea8188b56(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_544eeea8188b56(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_937f2fd751f955(left._read(2), right._read(2))

def _zero_d33b500c465e55():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_zero_475ff460d33171(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_d7ce7730bc1402(), _zero_97ea5c2c70cb8d(), _zero_581dfafa0f836b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_14d64c47cc97dc(), _zero_14d64c47cc97dc(), _zero_5c67a6a7e1010b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_e18b50ad06c684())

def _copy_d33b500c465e55(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_copy_475ff460d33171(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_d7ce7730bc1402(value._read(4), deep), _copy_97ea5c2c70cb8d(value._read(5), deep), _copy_581dfafa0f836b(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_cf47aa713f0633(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_14d64c47cc97dc(value._read(10), deep), _copy_14d64c47cc97dc(value._read(11), deep), _copy_5c67a6a7e1010b(value._read(12), deep), _copy_25eaeffadb79e2(value._read(13), deep), _copy_cf47aa713f0633(value._read(14), deep), _copy_cf47aa713f0633(value._read(15), deep), _copy_cf47aa713f0633(value._read(16), deep), _copy_25eaeffadb79e2(value._read(17), deep), _copy_e18b50ad06c684(value._read(18), deep))

def _store_d33b500c465e55(previous, value):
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
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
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
    previous._write(18, _store_e18b50ad06c684(previous._peek(18), field18))
    return previous

def _equal_d33b500c465e55(left, right):
    return _equal_475ff460d33171(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_d7ce7730bc1402(left._read(4), right._read(4)) and _equal_97ea5c2c70cb8d(left._read(5), right._read(5)) and _equal_581dfafa0f836b(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_cf47aa713f0633(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_14d64c47cc97dc(left._read(10), right._read(10)) and _equal_14d64c47cc97dc(left._read(11), right._read(11)) and _equal_5c67a6a7e1010b(left._read(12), right._read(12)) and _equal_25eaeffadb79e2(left._read(13), right._read(13)) and _equal_cf47aa713f0633(left._read(14), right._read(14)) and _equal_cf47aa713f0633(left._read(15), right._read(15)) and _equal_cf47aa713f0633(left._read(16), right._read(16)) and _equal_25eaeffadb79e2(left._read(17), right._read(17)) and _equal_e18b50ad06c684(left._read(18), right._read(18))

def _zero_f1b24fd082e048():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_zero_cf47aa713f0633(), _zero_e18b50ad06c684())

def _copy_f1b24fd082e048(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_copy_cf47aa713f0633(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep))

def _store_f1b24fd082e048(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    return previous

def _equal_f1b24fd082e048(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1))

def _zero_fdbb9e3bdf5beb():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684())

def _copy_fdbb9e3bdf5beb(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep))

def _store_fdbb9e3bdf5beb(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    return previous

def _equal_fdbb9e3bdf5beb(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2))

def _zero_798c909ec39116():
    return None

def _copy_798c909ec39116(value, deep=False):
    return value

def _store_798c909ec39116(previous, value):
    return value

def _equal_798c909ec39116(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_689ea360522c27():
    return None

def _copy_689ea360522c27(value, deep=False):
    return value

def _store_689ea360522c27(previous, value):
    return value

def _equal_689ea360522c27(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d0f4dbf7bdebd8():
    return None

def _copy_d0f4dbf7bdebd8(value, deep=False):
    return value

def _store_d0f4dbf7bdebd8(previous, value):
    return value

def _equal_d0f4dbf7bdebd8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_4b33fc404c64ee():
    return None

def _copy_4b33fc404c64ee(value, deep=False):
    return value

def _store_4b33fc404c64ee(previous, value):
    return value

def _equal_4b33fc404c64ee(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a4d77831b1328e():
    return None

def _copy_a4d77831b1328e(value, deep=False):
    return value

def _store_a4d77831b1328e(previous, value):
    return value

def _equal_a4d77831b1328e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_64506c345e6a45():
    return None

def _copy_64506c345e6a45(value, deep=False):
    return value

def _store_64506c345e6a45(previous, value):
    return value

def _equal_64506c345e6a45(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e76c9df5bbe4a7():
    return None

def _copy_e76c9df5bbe4a7(value, deep=False):
    return value

def _store_e76c9df5bbe4a7(previous, value):
    return value

def _equal_e76c9df5bbe4a7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_864ec40c404f96():
    return None

def _copy_864ec40c404f96(value, deep=False):
    return value

def _store_864ec40c404f96(previous, value):
    return value

def _equal_864ec40c404f96(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c6ebd5bb45e029():
    return None

def _copy_c6ebd5bb45e029(value, deep=False):
    return value

def _store_c6ebd5bb45e029(previous, value):
    return value

def _equal_c6ebd5bb45e029(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_852028d53136f7():
    return None

def _copy_852028d53136f7(value, deep=False):
    return value

def _store_852028d53136f7(previous, value):
    return value

def _equal_852028d53136f7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_14c017d1e02b81():
    return None

def _copy_14c017d1e02b81(value, deep=False):
    return value

def _store_14c017d1e02b81(previous, value):
    return value

def _equal_14c017d1e02b81(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_597fa247313ac7():
    return None

def _copy_597fa247313ac7(value, deep=False):
    return value

def _store_597fa247313ac7(previous, value):
    return value

def _equal_597fa247313ac7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e73a625f139767():
    return None

def _copy_e73a625f139767(value, deep=False):
    return value

def _store_e73a625f139767(previous, value):
    return value

def _equal_e73a625f139767(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e1f0eac01b0e40():
    return None

def _copy_e1f0eac01b0e40(value, deep=False):
    return value

def _store_e1f0eac01b0e40(previous, value):
    return value

def _equal_e1f0eac01b0e40(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_de879ed23c0f1c():
    return None

def _copy_de879ed23c0f1c(value, deep=False):
    return value

def _store_de879ed23c0f1c(previous, value):
    return value

def _equal_de879ed23c0f1c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d09874aba3b86e():
    return None

def _copy_d09874aba3b86e(value, deep=False):
    return value

def _store_d09874aba3b86e(previous, value):
    return value

def _equal_d09874aba3b86e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3621e05e027233():
    return None

def _copy_3621e05e027233(value, deep=False):
    return value

def _store_3621e05e027233(previous, value):
    return value

def _equal_3621e05e027233(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6452d6f697a666():
    return None

def _copy_6452d6f697a666(value, deep=False):
    return value

def _store_6452d6f697a666(previous, value):
    return value

def _equal_6452d6f697a666(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_58fec3ae6561e1():
    return None

def _copy_58fec3ae6561e1(value, deep=False):
    return value

def _store_58fec3ae6561e1(previous, value):
    return value

def _equal_58fec3ae6561e1(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5a52c0696b58c6():
    return None

def _copy_5a52c0696b58c6(value, deep=False):
    return value

def _store_5a52c0696b58c6(previous, value):
    return value

def _equal_5a52c0696b58c6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_66d27c86a963d0():
    return None

def _copy_66d27c86a963d0(value, deep=False):
    return value

def _store_66d27c86a963d0(previous, value):
    return value

def _equal_66d27c86a963d0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d1bba3764bf7b2():
    return None

def _copy_d1bba3764bf7b2(value, deep=False):
    return value

def _store_d1bba3764bf7b2(previous, value):
    return value

def _equal_d1bba3764bf7b2(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9d7f86906d0d9b():
    return None

def _copy_9d7f86906d0d9b(value, deep=False):
    return value

def _store_9d7f86906d0d9b(previous, value):
    return value

def _equal_9d7f86906d0d9b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_36db047ce8050f():
    return None

def _copy_36db047ce8050f(value, deep=False):
    return value

def _store_36db047ce8050f(previous, value):
    return value

def _equal_36db047ce8050f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bac2e91c7f2896():
    return None

def _copy_bac2e91c7f2896(value, deep=False):
    return value

def _store_bac2e91c7f2896(previous, value):
    return value

def _equal_bac2e91c7f2896(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1b70f491f92c94():
    return None

def _copy_1b70f491f92c94(value, deep=False):
    return value

def _store_1b70f491f92c94(previous, value):
    return value

def _equal_1b70f491f92c94(left, right):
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

def _zero_46b0d2e63ed320():
    return None

def _copy_46b0d2e63ed320(value, deep=False):
    return value

def _store_46b0d2e63ed320(previous, value):
    return value

def _equal_46b0d2e63ed320(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_346c4371b88715():
    return None

def _copy_346c4371b88715(value, deep=False):
    return value

def _store_346c4371b88715(previous, value):
    return value

def _equal_346c4371b88715(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_be596f1864d39b():
    return None

def _copy_be596f1864d39b(value, deep=False):
    return value

def _store_be596f1864d39b(previous, value):
    return value

def _equal_be596f1864d39b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f2f00db82a41ab():
    return None

def _copy_f2f00db82a41ab(value, deep=False):
    return value

def _store_f2f00db82a41ab(previous, value):
    return value

def _equal_f2f00db82a41ab(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_64d9a8d015e518():
    return None

def _copy_64d9a8d015e518(value, deep=False):
    return value

def _store_64d9a8d015e518(previous, value):
    return value

def _equal_64d9a8d015e518(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_404adf8866b4e6():
    return None

def _copy_404adf8866b4e6(value, deep=False):
    return value

def _store_404adf8866b4e6(previous, value):
    return value

def _equal_404adf8866b4e6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_27277b90e56328():
    return None

def _copy_27277b90e56328(value, deep=False):
    return value

def _store_27277b90e56328(previous, value):
    return value

def _equal_27277b90e56328(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bdd9f7ddc394c0():
    return None

def _copy_bdd9f7ddc394c0(value, deep=False):
    return value

def _store_bdd9f7ddc394c0(previous, value):
    return value

def _equal_bdd9f7ddc394c0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1eb5d776b86817():
    return None

def _copy_1eb5d776b86817(value, deep=False):
    return value

def _store_1eb5d776b86817(previous, value):
    return value

def _equal_1eb5d776b86817(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_14d64c47cc97dc():
    return None

def _copy_14d64c47cc97dc(value, deep=False):
    return value

def _store_14d64c47cc97dc(previous, value):
    return value

def _equal_14d64c47cc97dc(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_475ff460d33171():
    return None

def _copy_475ff460d33171(value, deep=False):
    return value

def _store_475ff460d33171(previous, value):
    return value

def _equal_475ff460d33171(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5c67a6a7e1010b():
    return None

def _copy_5c67a6a7e1010b(value, deep=False):
    return value

def _store_5c67a6a7e1010b(previous, value):
    return value

def _equal_5c67a6a7e1010b(left, right):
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

def _zero_3b54b4f98ba02f():
    return _Vector([], 0)

def _copy_3b54b4f98ba02f(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_e18b50ad06c684(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_3b54b4f98ba02f(previous, value):
    return value

def _equal_3b54b4f98ba02f(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_e18b50ad06c684(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_224850dbec98b7():
    return _Vector([], 0)

def _copy_224850dbec98b7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_45c604a1f57700(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_224850dbec98b7(previous, value):
    return value

def _equal_224850dbec98b7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_45c604a1f57700(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_18a688765bc384():
    return _Vector([], 0)

def _copy_18a688765bc384(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_689ea360522c27(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_18a688765bc384(previous, value):
    return value

def _equal_18a688765bc384(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_689ea360522c27(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_4981f9dcb8c05b():
    return _Vector([], 0)

def _copy_4981f9dcb8c05b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_4b33fc404c64ee(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_4981f9dcb8c05b(previous, value):
    return value

def _equal_4981f9dcb8c05b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_4b33fc404c64ee(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_23c4fb8676c394():
    return _Vector([], 0)

def _copy_23c4fb8676c394(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_e1f0eac01b0e40(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_23c4fb8676c394(previous, value):
    return value

def _equal_23c4fb8676c394(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_e1f0eac01b0e40(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_25d6596de07cc9():
    return _Vector([], 0)

def _copy_25d6596de07cc9(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_5a52c0696b58c6(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_25d6596de07cc9(previous, value):
    return value

def _equal_25d6596de07cc9(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_5a52c0696b58c6(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_ce6e0950826bb4():
    return _Vector([], 0)

def _copy_ce6e0950826bb4(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_9d7f86906d0d9b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ce6e0950826bb4(previous, value):
    return value

def _equal_ce6e0950826bb4(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_9d7f86906d0d9b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_80367009e84d77():
    return _Vector([], 0)

def _copy_80367009e84d77(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_36db047ce8050f(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_80367009e84d77(previous, value):
    return value

def _equal_80367009e84d77(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_36db047ce8050f(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a7bf8e9fbe5f0c():
    return _Vector([], 0)

def _copy_a7bf8e9fbe5f0c(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_bac2e91c7f2896(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a7bf8e9fbe5f0c(previous, value):
    return value

def _equal_a7bf8e9fbe5f0c(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_bac2e91c7f2896(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_171013745dc178():
    return _Vector([], 0)

def _copy_171013745dc178(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1b70f491f92c94(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_171013745dc178(previous, value):
    return value

def _equal_171013745dc178(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1b70f491f92c94(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_472e7f17ffd688():
    return None

def _copy_472e7f17ffd688(value, deep=False):
    return value

def _store_472e7f17ffd688(previous, value):
    return value

def _equal_472e7f17ffd688(left, right):
    return left == right

def _zero_9490195b316401():
    return None

def _copy_9490195b316401(value, deep=False):
    return value

def _store_9490195b316401(previous, value):
    return value

def _equal_9490195b316401(left, right):
    return left == right
