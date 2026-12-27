from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638 import types as unit_7c31b37bd0b6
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

def _zero_b1f5570d8dbb16():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_10706____8aca539e24._empty_0

def _copy_b1f5570d8dbb16(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b1f5570d8dbb16(value, operands):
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

def _store_b1f5570d8dbb16(previous, value):
    return value

def _equal_b1f5570d8dbb16(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7bc36148b89082():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, [_Cell(_zero_33e0dd155dffea()), _Cell(_zero_cf47aa713f0633())])

def _copy_7bc36148b89082(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, (payload[0].get(), payload[1].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, [_Cell(_copy_33e0dd155dffea(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(1, [_Cell(_copy_1aae260824799b(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [_Cell(_copy_1aae260824799b(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7bc36148b89082(value, operands):
    tag = value.tag
    if tag == 0:
        field0 = value._read(0)
        value._read(1)
        if operands is not None:
            operands.append(field0)
        return tag
    retained = _copy_7bc36148b89082(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_7bc36148b89082(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_33e0dd155dffea(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_1aae260824799b(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_1aae260824799b(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_7bc36148b89082(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_33e0dd155dffea(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 1:
        return _equal_1aae260824799b(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_1aae260824799b(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_7b93b434992665():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, [_Cell(_zero_e8d5e65a1384c3())])

def _copy_7b93b434992665(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, [_Cell(_copy_e8d5e65a1384c3(value.cells[0].get(), deep))])
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, [_Cell(_copy_33e0dd155dffea(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, [_Cell(_copy_33e0dd155dffea(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(3, [_Cell(_copy_7bc36148b89082(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(4, [_Cell(_copy_1aae260824799b(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, [_Cell(_copy_eacdeeaa4d7191(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7b93b434992665(value, operands):
    tag = value.tag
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
    retained = _copy_7b93b434992665(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_7b93b434992665(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_e8d5e65a1384c3(previous.cells[0].value, values[0])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_33e0dd155dffea(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_33e0dd155dffea(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_7bc36148b89082(previous.cells[0].value, values[0])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_1aae260824799b(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_eacdeeaa4d7191(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_7b93b434992665(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_e8d5e65a1384c3(left.cells[0].get(), right.cells[0].get())
    if left.tag == 1:
        return _equal_33e0dd155dffea(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_33e0dd155dffea(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_7bc36148b89082(left.cells[0].get(), right.cells[0].get())
    if left.tag == 4:
        return _equal_1aae260824799b(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_eacdeeaa4d7191(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_64e154c34fa9f4():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(0, [])

def _copy_64e154c34fa9f4(value, deep=False):
    if value.tag == 0:
        return value
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(1, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(1, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(1, [_Cell(_copy_1b2e42a91c87d5(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(2, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(2, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(2, [_Cell(_copy_b0d92f9ec195af(value.cells[0].get(), deep))])
    if value.tag == 3:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(3, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(3, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(3, [_Cell(_copy_27cd7051421fce(value.cells[0].get(), deep)), _Cell(_copy_d342069ceb08bf(value.cells[1].get(), deep)), _Cell(_copy_8e7c67a7aa86ae(value.cells[2].get(), deep))])
    if value.tag == 4:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(4, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(4, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(5, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(5, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_5c33318bc0189f(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(6, [_Cell(_copy_1aae260824799b(value.cells[0].get(), deep)), _Cell(_copy_1aae260824799b(value.cells[1].get(), deep)), _Cell(_copy_27cd7051421fce(value.cells[2].get(), deep))])
    if value.tag == 7:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(7, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(7, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[1].get(), deep))])
    if value.tag == 8:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(8, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(8, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 9:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(9, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(9, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(9, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[1].get(), deep))])
    if value.tag == 10:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(10, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(10, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[1].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 11:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(11, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9b64e263fc6eb7(value.cells[1].get(), deep)), _Cell(_copy_1aae260824799b(value.cells[2].get(), deep))])
    if value.tag == 12:
        return value
    if value.tag == 13:
        return value
    if value.tag == 14:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(14, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(14, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(14, [_Cell(_copy_30fda24e44bee9(value.cells[0].get(), deep))])
    if value.tag == 15:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(15, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_1aae260824799b(value.cells[3].get(), deep))])
    if value.tag == 16:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(16, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(16, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(16, [_Cell(_copy_210bbac11e06fc(value.cells[0].get(), deep)), _Cell(_copy_2e8aebae9ba86c(value.cells[1].get(), deep)), _Cell(_copy_25cc96c910fd01(value.cells[2].get(), deep)), _Cell(_copy_141885695f4d02(value.cells[3].get(), deep)), _Cell(_copy_b7737ca2bc04cd(value.cells[4].get(), deep))])
    if value.tag == 17:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(17, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(17, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(17, [_Cell(_copy_8e1acdcdb24322(value.cells[0].get(), deep))])
    if value.tag == 18:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(18, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(18, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(18, [_Cell(_copy_8e1acdcdb24322(value.cells[0].get(), deep))])
    if value.tag == 19:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(19, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(19, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(19, [_Cell(_copy_aeaec51e35d95d(value.cells[0].get(), deep))])
    if value.tag == 20:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(20, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(20, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(20, [_Cell(_copy_aeaec51e35d95d(value.cells[0].get(), deep))])
    if value.tag == 21:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(21, [_Cell(_copy_1aae260824799b(value.cells[0].get(), deep))])
    if value.tag == 22:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(22, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(22, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(22, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_59619313b86c8f(value.cells[2].get(), deep))])
    if value.tag == 23:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(23, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(23, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(23, [_Cell(_copy_f1659f68e00f17(value.cells[0].get(), deep))])
    if value.tag == 24:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(24, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(24, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(24, [_Cell(_copy_39bb3350807375(value.cells[0].get(), deep))])
    if value.tag == 25:
        return value
    if value.tag == 26:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(26, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(26, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(26, [_Cell(_copy_33f7aa8cda67f3(value.cells[0].get(), deep))])
    if value.tag == 27:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(27, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(27, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(27, [_Cell(_copy_2b58a4d903e829(value.cells[0].get(), deep))])
    if value.tag == 28:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(28, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(28, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(28, [_Cell(_copy_c1963a12380b84(value.cells[0].get(), deep))])
    if value.tag == 29:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(29, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(29, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(29, [_Cell(_copy_42210752dc2ef4(value.cells[0].get(), deep))])
    if value.tag == 30:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(30, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(30, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(30, [_Cell(_copy_332b333703e17e(value.cells[0].get(), deep)), _Cell(_copy_255590353dd5d2(value.cells[1].get(), deep))])
    if value.tag == 31:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(31, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(31, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(31, [_Cell(_copy_fae1c5515968f0(value.cells[0].get(), deep))])
    if value.tag == 32:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(32, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(32, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(), payload[5].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(32, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[3].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[4].get(), deep)), _Cell(_copy_27cd7051421fce(value.cells[5].get(), deep))])
    if value.tag == 33:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(33, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(33, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(33, [_Cell(_copy_de778f8724e7c6(value.cells[0].get(), deep))])
    if value.tag == 34:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(34, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(34, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(34, [_Cell(_copy_829c70408e4f55(value.cells[0].get(), deep))])
    if value.tag == 35:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122(35, [_Cell(_copy_30fda24e44bee9(value.cells[0].get(), deep)), _Cell(_copy_448c3df78a8c24(value.cells[1].get(), deep))])
    if value.tag == 36:
        return value
    if value.tag == 37:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_64e154c34fa9f4(value, operands):
    tag = value.tag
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
    if tag == 22:
        value._read(0)
        value._read(1)
        field2 = value._read(2)
        if operands is not None:
            operands.append(field2)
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
    retained = _copy_64e154c34fa9f4(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_64e154c34fa9f4(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_4856____ed6c932122) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_1b2e42a91c87d5(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_b0d92f9ec195af(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_27cd7051421fce(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d342069ceb08bf(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_8e7c67a7aa86ae(previous.cells[2].value, values[2])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_39bb3350807375(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_5c33318bc0189f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 6:
        previous.cells[0].value = _store_1aae260824799b(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_1aae260824799b(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_27cd7051421fce(previous.cells[2].value, values[2])
        return previous
    if value.tag == 7:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_39bb3350807375(previous.cells[1].value, values[1])
        return previous
    if value.tag == 8:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        return previous
    if value.tag == 9:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_39bb3350807375(previous.cells[1].value, values[1])
        return previous
    if value.tag == 10:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_39bb3350807375(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_39bb3350807375(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 11:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9b64e263fc6eb7(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_1aae260824799b(previous.cells[2].value, values[2])
        return previous
    if value.tag == 12:
        return previous
    if value.tag == 13:
        return previous
    if value.tag == 14:
        previous.cells[0].value = _store_30fda24e44bee9(previous.cells[0].value, values[0])
        return previous
    if value.tag == 15:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_25eaeffadb79e2(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_1aae260824799b(previous.cells[3].value, values[3])
        return previous
    if value.tag == 16:
        previous.cells[0].value = _store_210bbac11e06fc(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_2e8aebae9ba86c(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25cc96c910fd01(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_141885695f4d02(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_b7737ca2bc04cd(previous.cells[4].value, values[4])
        return previous
    if value.tag == 17:
        previous.cells[0].value = _store_8e1acdcdb24322(previous.cells[0].value, values[0])
        return previous
    if value.tag == 18:
        previous.cells[0].value = _store_8e1acdcdb24322(previous.cells[0].value, values[0])
        return previous
    if value.tag == 19:
        previous.cells[0].value = _store_aeaec51e35d95d(previous.cells[0].value, values[0])
        return previous
    if value.tag == 20:
        previous.cells[0].value = _store_aeaec51e35d95d(previous.cells[0].value, values[0])
        return previous
    if value.tag == 21:
        previous.cells[0].value = _store_1aae260824799b(previous.cells[0].value, values[0])
        return previous
    if value.tag == 22:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_59619313b86c8f(previous.cells[2].value, values[2])
        return previous
    if value.tag == 23:
        previous.cells[0].value = _store_f1659f68e00f17(previous.cells[0].value, values[0])
        return previous
    if value.tag == 24:
        previous.cells[0].value = _store_39bb3350807375(previous.cells[0].value, values[0])
        return previous
    if value.tag == 25:
        return previous
    if value.tag == 26:
        previous.cells[0].value = _store_33f7aa8cda67f3(previous.cells[0].value, values[0])
        return previous
    if value.tag == 27:
        previous.cells[0].value = _store_2b58a4d903e829(previous.cells[0].value, values[0])
        return previous
    if value.tag == 28:
        previous.cells[0].value = _store_c1963a12380b84(previous.cells[0].value, values[0])
        return previous
    if value.tag == 29:
        previous.cells[0].value = _store_42210752dc2ef4(previous.cells[0].value, values[0])
        return previous
    if value.tag == 30:
        previous.cells[0].value = _store_332b333703e17e(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_255590353dd5d2(previous.cells[1].value, values[1])
        return previous
    if value.tag == 31:
        previous.cells[0].value = _store_fae1c5515968f0(previous.cells[0].value, values[0])
        return previous
    if value.tag == 32:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_f1ca25e7a6e0a6(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_25eaeffadb79e2(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_f1ca25e7a6e0a6(previous.cells[4].value, values[4])
        previous.cells[5].value = _store_27cd7051421fce(previous.cells[5].value, values[5])
        return previous
    if value.tag == 33:
        previous.cells[0].value = _store_de778f8724e7c6(previous.cells[0].value, values[0])
        return previous
    if value.tag == 34:
        previous.cells[0].value = _store_829c70408e4f55(previous.cells[0].value, values[0])
        return previous
    if value.tag == 35:
        previous.cells[0].value = _store_30fda24e44bee9(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_448c3df78a8c24(previous.cells[1].value, values[1])
        return previous
    if value.tag == 36:
        return previous
    if value.tag == 37:
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_64e154c34fa9f4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_1b2e42a91c87d5(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_b0d92f9ec195af(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_27cd7051421fce(left.cells[0].get(), right.cells[0].get()) and _equal_d342069ceb08bf(left.cells[1].get(), right.cells[1].get()) and _equal_8e7c67a7aa86ae(left.cells[2].get(), right.cells[2].get())
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_39bb3350807375(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_5c33318bc0189f(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 6:
        return _equal_1aae260824799b(left.cells[0].get(), right.cells[0].get()) and _equal_1aae260824799b(left.cells[1].get(), right.cells[1].get()) and _equal_27cd7051421fce(left.cells[2].get(), right.cells[2].get())
    if left.tag == 7:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_39bb3350807375(left.cells[1].get(), right.cells[1].get())
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get())
    if left.tag == 9:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_39bb3350807375(left.cells[1].get(), right.cells[1].get())
    if left.tag == 10:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_39bb3350807375(left.cells[1].get(), right.cells[1].get()) and _equal_39bb3350807375(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 11:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9b64e263fc6eb7(left.cells[1].get(), right.cells[1].get()) and _equal_1aae260824799b(left.cells[2].get(), right.cells[2].get())
    if left.tag == 12:
        return True
    if left.tag == 13:
        return True
    if left.tag == 14:
        return _equal_30fda24e44bee9(left.cells[0].get(), right.cells[0].get())
    if left.tag == 15:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_25eaeffadb79e2(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_1aae260824799b(left.cells[3].get(), right.cells[3].get())
    if left.tag == 16:
        return _equal_210bbac11e06fc(left.cells[0].get(), right.cells[0].get()) and _equal_2e8aebae9ba86c(left.cells[1].get(), right.cells[1].get()) and _equal_25cc96c910fd01(left.cells[2].get(), right.cells[2].get()) and _equal_141885695f4d02(left.cells[3].get(), right.cells[3].get()) and _equal_b7737ca2bc04cd(left.cells[4].get(), right.cells[4].get())
    if left.tag == 17:
        return _equal_8e1acdcdb24322(left.cells[0].get(), right.cells[0].get())
    if left.tag == 18:
        return _equal_8e1acdcdb24322(left.cells[0].get(), right.cells[0].get())
    if left.tag == 19:
        return _equal_aeaec51e35d95d(left.cells[0].get(), right.cells[0].get())
    if left.tag == 20:
        return _equal_aeaec51e35d95d(left.cells[0].get(), right.cells[0].get())
    if left.tag == 21:
        return _equal_1aae260824799b(left.cells[0].get(), right.cells[0].get())
    if left.tag == 22:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_59619313b86c8f(left.cells[2].get(), right.cells[2].get())
    if left.tag == 23:
        return _equal_f1659f68e00f17(left.cells[0].get(), right.cells[0].get())
    if left.tag == 24:
        return _equal_39bb3350807375(left.cells[0].get(), right.cells[0].get())
    if left.tag == 25:
        return True
    if left.tag == 26:
        return _equal_33f7aa8cda67f3(left.cells[0].get(), right.cells[0].get())
    if left.tag == 27:
        return _equal_2b58a4d903e829(left.cells[0].get(), right.cells[0].get())
    if left.tag == 28:
        return _equal_c1963a12380b84(left.cells[0].get(), right.cells[0].get())
    if left.tag == 29:
        return _equal_42210752dc2ef4(left.cells[0].get(), right.cells[0].get())
    if left.tag == 30:
        return _equal_332b333703e17e(left.cells[0].get(), right.cells[0].get()) and _equal_255590353dd5d2(left.cells[1].get(), right.cells[1].get())
    if left.tag == 31:
        return _equal_fae1c5515968f0(left.cells[0].get(), right.cells[0].get())
    if left.tag == 32:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_f1ca25e7a6e0a6(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_25eaeffadb79e2(left.cells[3].get(), right.cells[3].get()) and _equal_f1ca25e7a6e0a6(left.cells[4].get(), right.cells[4].get()) and _equal_27cd7051421fce(left.cells[5].get(), right.cells[5].get())
    if left.tag == 33:
        return _equal_de778f8724e7c6(left.cells[0].get(), right.cells[0].get())
    if left.tag == 34:
        return _equal_829c70408e4f55(left.cells[0].get(), right.cells[0].get())
    if left.tag == 35:
        return _equal_30fda24e44bee9(left.cells[0].get(), right.cells[0].get()) and _equal_448c3df78a8c24(left.cells[1].get(), right.cells[1].get())
    if left.tag == 36:
        return True
    if left.tag == 37:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_448c3df78a8c24():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3362____cf8caa7ac7._empty_0

def _copy_448c3df78a8c24(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3362____cf8caa7ac7(1, [_Cell(_copy_ac8d6b94b57e93(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_448c3df78a8c24(value, operands):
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

def _store_448c3df78a8c24(previous, value):
    return value

def _equal_448c3df78a8c24(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_ac8d6b94b57e93(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_1aae260824799b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0

def _copy_1aae260824799b(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 5:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(5, [_Cell(_copy_24c1874357ce3b(value.cells[0].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(6, [_Cell(_copy_ee94162e827f76(value.cells[0].get(), deep))])
    if value.tag == 7:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1aae260824799b(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 8:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 1, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1aae260824799b(previous, value):
    return value

def _equal_1aae260824799b(left, right):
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
        return _equal_24c1874357ce3b(left._read(0), right._read(0))
    if left.tag == 6:
        return _equal_ee94162e827f76(left._read(0), right._read(0))
    if left.tag == 7:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_47ed6ce4d8b242():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4247____d87af56b24._empty_0

def _copy_47ed6ce4d8b242(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4247____d87af56b24(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_47ed6ce4d8b242(value, operands):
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

def _store_47ed6ce4d8b242(previous, value):
    return value

def _equal_47ed6ce4d8b242(left, right):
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
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(4, [_Cell(_copy_36db047ce8050f(value.cells[0].get(), deep)), _Cell(_copy_4a8100a3c7b3e2(value.cells[1].get(), deep))])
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
        return _equal_36db047ce8050f(left._read(0), right._read(0)) and _equal_4a8100a3c7b3e2(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_cf47aa713f0633():
    return 0.0

def _copy_cf47aa713f0633(value, deep=False):
    return value

def _store_cf47aa713f0633(previous, value):
    return value

def _equal_cf47aa713f0633(left, right):
    return left == right

def _zero_afa5abcbcc98ed():
    return None

def _copy_afa5abcbcc98ed(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_afa5abcbcc98ed(previous, value):
    return value

def _equal_afa5abcbcc98ed(left, right):
    return left == right

def _zero_141885695f4d02():
    return None

def _copy_141885695f4d02(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_141885695f4d02(previous, value):
    return value

def _equal_141885695f4d02(left, right):
    return left == right

def _zero_ac8d6b94b57e93():
    return None

def _copy_ac8d6b94b57e93(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_ac8d6b94b57e93(previous, value):
    return value

def _equal_ac8d6b94b57e93(left, right):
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

def _zero_4a8100a3c7b3e2():
    return None

def _copy_4a8100a3c7b3e2(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_4a8100a3c7b3e2(previous, value):
    return value

def _equal_4a8100a3c7b3e2(left, right):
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

def _zero_b7737ca2bc04cd():
    return None

def _copy_b7737ca2bc04cd(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_b7737ca2bc04cd(previous, value):
    return value

def _equal_b7737ca2bc04cd(left, right):
    return left == right

def _zero_5c33318bc0189f():
    return None

def _copy_5c33318bc0189f(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_5c33318bc0189f(previous, value):
    return value

def _equal_5c33318bc0189f(left, right):
    return left == right

def _zero_efa1b6503615ec():
    return None

def _copy_efa1b6503615ec(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_efa1b6503615ec(previous, value):
    return value

def _equal_efa1b6503615ec(left, right):
    return left == right

def _zero_2e8aebae9ba86c():
    return None

def _copy_2e8aebae9ba86c(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_2e8aebae9ba86c(previous, value):
    return value

def _equal_2e8aebae9ba86c(left, right):
    return left == right

def _zero_9b64e263fc6eb7():
    return None

def _copy_9b64e263fc6eb7(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9b64e263fc6eb7(previous, value):
    return value

def _equal_9b64e263fc6eb7(left, right):
    return left == right

def _zero_39bb3350807375():
    return None

def _copy_39bb3350807375(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_39bb3350807375(previous, value):
    return value

def _equal_39bb3350807375(left, right):
    return left == right

def _zero_25cc96c910fd01():
    return None

def _copy_25cc96c910fd01(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_25cc96c910fd01(previous, value):
    return value

def _equal_25cc96c910fd01(left, right):
    return left == right

def _zero_30fda24e44bee9():
    return None

def _copy_30fda24e44bee9(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_30fda24e44bee9(previous, value):
    return value

def _equal_30fda24e44bee9(left, right):
    return left == right

def _zero_210bbac11e06fc():
    return None

def _copy_210bbac11e06fc(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_210bbac11e06fc(previous, value):
    return value

def _equal_210bbac11e06fc(left, right):
    return left == right

def _zero_8a7eabb444e796():
    return None

def _copy_8a7eabb444e796(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_8a7eabb444e796(previous, value):
    return value

def _equal_8a7eabb444e796(left, right):
    return left == right

def _zero_33e0dd155dffea():
    return None

def _copy_33e0dd155dffea(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_33e0dd155dffea(previous, value):
    return value

def _equal_33e0dd155dffea(left, right):
    return left == right

def _zero_ad488ecab7f601():
    return None

def _copy_ad488ecab7f601(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_ad488ecab7f601(previous, value):
    return value

def _equal_ad488ecab7f601(left, right):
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

def _zero_b8fe10dd8a1ed5():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_zero_1aae260824799b(), _zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_b8fe10dd8a1ed5(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_copy_1aae260824799b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_b8fe10dd8a1ed5(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_b8fe10dd8a1ed5(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_6bd9df5a0747fb():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_zero_1aae260824799b(), _zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_6bd9df5a0747fb(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_copy_1aae260824799b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_6bd9df5a0747fb(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_6bd9df5a0747fb(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_14e7b0106672e6():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_zero_c4c6dfa582008f(), _zero_27cd7051421fce())

def _copy_14e7b0106672e6(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_copy_c4c6dfa582008f(value._read(0), deep), _copy_27cd7051421fce(value._read(1), deep))

def _store_14e7b0106672e6(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_14e7b0106672e6(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_27cd7051421fce(left._read(1), right._read(1))

def _zero_e4608c465bfb12():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_e4608c465bfb12(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_copy_1aae260824799b(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep))

def _store_e4608c465bfb12(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_e4608c465bfb12(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3))

def _zero_d2570de331b3bc():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_zero_bec368bd94d62d(), _zero_1b70f491f92c94(), _zero_1aae260824799b(), _zero_27cd7051421fce(), _zero_33e0dd155dffea(), _zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_270df70fcdffa4(), _zero_64335ca40b48de(), _zero_a446f50c91a1a6(), _zero_c6ead18a6f32c4())

def _copy_d2570de331b3bc(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_copy_bec368bd94d62d(value._read(0), deep), _copy_1b70f491f92c94(value._read(1), deep), _copy_1aae260824799b(value._read(2), deep), _copy_27cd7051421fce(value._read(3), deep), _copy_33e0dd155dffea(value._read(4), deep), _copy_1aae260824799b(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_270df70fcdffa4(value._read(9), deep), _copy_64335ca40b48de(value._read(10), deep), _copy_a446f50c91a1a6(value._read(11), deep), _copy_c6ead18a6f32c4(value._read(12), deep))

def _store_d2570de331b3bc(previous, value):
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
    previous._write(2, _store_1aae260824799b(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, _store_1aae260824799b(previous._peek(5), field5))
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_d2570de331b3bc(left, right):
    return _equal_bec368bd94d62d(left._read(0), right._read(0)) and _equal_1b70f491f92c94(left._read(1), right._read(1)) and _equal_1aae260824799b(left._read(2), right._read(2)) and _equal_27cd7051421fce(left._read(3), right._read(3)) and _equal_33e0dd155dffea(left._read(4), right._read(4)) and _equal_1aae260824799b(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_270df70fcdffa4(left._read(9), right._read(9)) and _equal_64335ca40b48de(left._read(10), right._read(10)) and _equal_a446f50c91a1a6(left._read(11), right._read(11)) and _equal_c6ead18a6f32c4(left._read(12), right._read(12))

def _zero_e72f8c309582c0():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(_zero_c4c6dfa582008f(), _zero_689ea360522c27())

def _copy_e72f8c309582c0(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(_copy_c4c6dfa582008f(value._read(0), deep), _copy_689ea360522c27(value._read(1), deep))

def _store_e72f8c309582c0(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_e72f8c309582c0(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_689ea360522c27(left._read(1), right._read(1))

def _zero_7234ce3aaa919d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_13775____813cb077c1(_zero_27cd7051421fce(), _zero_27cd7051421fce(), _zero_d342069ceb08bf(), _zero_cf47aa713f0633())

def _copy_7234ce3aaa919d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_13775____813cb077c1(_copy_27cd7051421fce(value._read(0), deep), _copy_27cd7051421fce(value._read(1), deep), _copy_d342069ceb08bf(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_7234ce3aaa919d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_13775____813cb077c1):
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

def _equal_7234ce3aaa919d(left, right):
    return _equal_27cd7051421fce(left._read(0), right._read(0)) and _equal_27cd7051421fce(left._read(1), right._read(1)) and _equal_d342069ceb08bf(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_18fe81de1cf73b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9405____fc233c553c(_zero_c4c6dfa582008f(), _zero_4a8100a3c7b3e2(), _zero_30fda24e44bee9(), _zero_25eaeffadb79e2())

def _copy_18fe81de1cf73b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9405____fc233c553c(_copy_c4c6dfa582008f(value._read(0), deep), _copy_4a8100a3c7b3e2(value._read(1), deep), _copy_30fda24e44bee9(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_18fe81de1cf73b(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9405____fc233c553c):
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

def _equal_18fe81de1cf73b(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_4a8100a3c7b3e2(left._read(1), right._read(1)) and _equal_30fda24e44bee9(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_fa9dd0e4bb4412():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_8897____93743a09e9(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_fa9dd0e4bb4412(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_8897____93743a09e9(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_fa9dd0e4bb4412(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_8897____93743a09e9):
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

def _equal_fa9dd0e4bb4412(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_a9d3b53ae7ac1c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10117__5fdf78d71a(_zero_1aae260824799b(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_a9d3b53ae7ac1c(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10117__5fdf78d71a(_copy_1aae260824799b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_a9d3b53ae7ac1c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10117__5fdf78d71a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_a9d3b53ae7ac1c(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_73390193ff9681():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8359____c557d598b5(_zero_be596f1864d39b(), _zero_1aae260824799b())

def _copy_73390193ff9681(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8359____c557d598b5(_copy_be596f1864d39b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep))

def _store_73390193ff9681(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8359____c557d598b5):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    return previous

def _equal_73390193ff9681(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1))

def _zero_c6292d24a5e0cb():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8616____53e78994cc(_zero_829c70408e4f55(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_c6292d24a5e0cb(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8616____53e78994cc(_copy_829c70408e4f55(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_c6292d24a5e0cb(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8616____53e78994cc):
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

def _equal_c6292d24a5e0cb(left, right):
    return _equal_829c70408e4f55(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_6ec31e24ce477c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9022____95d3986e0b(_zero_cf47aa713f0633())

def _copy_6ec31e24ce477c(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9022____95d3986e0b(_copy_cf47aa713f0633(value._read(0), deep))

def _store_6ec31e24ce477c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9022____95d3986e0b):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_6ec31e24ce477c(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_478821ddc5f505():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13093____42a737c07c(_zero_1aae260824799b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_478821ddc5f505(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13093____42a737c07c(_copy_1aae260824799b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_478821ddc5f505(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13093____42a737c07c):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_478821ddc5f505(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_ccb5ea973e4aab():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10304____88a0bbdd07(_zero_1aae260824799b(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_1aae260824799b())

def _copy_ccb5ea973e4aab(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10304____88a0bbdd07(_copy_1aae260824799b(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_1aae260824799b(value._read(3), deep))

def _store_ccb5ea973e4aab(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10304____88a0bbdd07):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_1aae260824799b(previous._peek(3), field3))
    return previous

def _equal_ccb5ea973e4aab(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_1aae260824799b(left._read(3), right._read(3))

def _zero_cf20ee772ee2cb():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1923____0879e5e64d(_zero_8a7eabb444e796())

def _copy_cf20ee772ee2cb(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1923____0879e5e64d(_copy_8a7eabb444e796(value._read(0), deep))

def _store_cf20ee772ee2cb(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1923____0879e5e64d):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_cf20ee772ee2cb(left, right):
    return _equal_8a7eabb444e796(left._read(0), right._read(0))

def _zero_5b1bcdfd2b3ffa():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10014____d443d02fc8(_zero_1aae260824799b(), _zero_1aae260824799b(), _zero_1aae260824799b(), _zero_25eaeffadb79e2())

def _copy_5b1bcdfd2b3ffa(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10014____d443d02fc8(_copy_1aae260824799b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_1aae260824799b(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_5b1bcdfd2b3ffa(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10014____d443d02fc8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    previous._write(2, _store_1aae260824799b(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_5b1bcdfd2b3ffa(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_1aae260824799b(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_8d45a0a180ed2e():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19238____38a20573da(_zero_f1ca25e7a6e0a6(), _zero_a6c453af4b1e8d())

def _copy_8d45a0a180ed2e(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19238____38a20573da(_copy_f1ca25e7a6e0a6(value._read(0), deep), _copy_a6c453af4b1e8d(value._read(1), deep))

def _store_8d45a0a180ed2e(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19238____38a20573da):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_8d45a0a180ed2e(left, right):
    return _equal_f1ca25e7a6e0a6(left._read(0), right._read(0)) and _equal_a6c453af4b1e8d(left._read(1), right._read(1))

def _zero_d6fca273c0038b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9299___d4a9fea921(_zero_c4c6dfa582008f(), _zero_4a8100a3c7b3e2(), _zero_9ac46bd487e389())

def _copy_d6fca273c0038b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9299___d4a9fea921(_copy_c4c6dfa582008f(value._read(0), deep), _copy_4a8100a3c7b3e2(value._read(1), deep), _copy_9ac46bd487e389(value._read(2), deep))

def _store_d6fca273c0038b(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9299___d4a9fea921):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_d6fca273c0038b(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_4a8100a3c7b3e2(left._read(1), right._read(1)) and _equal_9ac46bd487e389(left._read(2), right._read(2))

def _zero_1690a3611f76d6():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_3902____2594aa30dc(_zero_1aae260824799b(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_15d0552dfe07a7(), _zero_47ed6ce4d8b242(), _zero_64e154c34fa9f4(), _zero_1aae260824799b(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_f1ca25e7a6e0a6(), _zero_27cd7051421fce())

def _copy_1690a3611f76d6(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_3902____2594aa30dc(_copy_1aae260824799b(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_15d0552dfe07a7(value._read(3), deep), _copy_47ed6ce4d8b242(value._read(4), deep), _copy_64e154c34fa9f4(value._read(5), deep), _copy_1aae260824799b(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep), _copy_c4c6dfa582008f(value._read(10), deep), _copy_f1ca25e7a6e0a6(value._read(11), deep), _copy_27cd7051421fce(value._read(12), deep))

def _store_1690a3611f76d6(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_3902____2594aa30dc):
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
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_47ed6ce4d8b242(previous._peek(4), field4))
    previous._write(5, _store_64e154c34fa9f4(previous._peek(5), field5))
    previous._write(6, _store_1aae260824799b(previous._peek(6), field6))
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_1690a3611f76d6(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_15d0552dfe07a7(left._read(3), right._read(3)) and _equal_47ed6ce4d8b242(left._read(4), right._read(4)) and _equal_64e154c34fa9f4(left._read(5), right._read(5)) and _equal_1aae260824799b(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9)) and _equal_c4c6dfa582008f(left._read(10), right._read(10)) and _equal_f1ca25e7a6e0a6(left._read(11), right._read(11)) and _equal_27cd7051421fce(left._read(12), right._read(12))

def _zero_712c0c83acdfd5():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_9712____af76221359(_zero_cf47aa713f0633(), _zero_1aae260824799b(), _zero_f2f00db82a41ab(), _zero_f2f00db82a41ab(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633())

def _copy_712c0c83acdfd5(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_9712____af76221359(_copy_cf47aa713f0633(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_f2f00db82a41ab(value._read(2), deep), _copy_f2f00db82a41ab(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep))

def _store_712c0c83acdfd5(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_9712____af76221359):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_712c0c83acdfd5(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_f2f00db82a41ab(left._read(2), right._read(2)) and _equal_f2f00db82a41ab(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5))

def _zero_33e61b853384ca():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9068____d01e009065(_zero_1aae260824799b(), _zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_33e61b853384ca(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9068____d01e009065(_copy_1aae260824799b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_33e61b853384ca(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9068____d01e009065):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_33e61b853384ca(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_17ff63f5b4f6c3():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1439____50a984f1a0(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_17ff63f5b4f6c3(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1439____50a984f1a0(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_17ff63f5b4f6c3(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1439____50a984f1a0):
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

def _equal_17ff63f5b4f6c3(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_1b8545de27067a():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_280077____a47579be3d(_zero_c0f300528e1685(), _zero_21a8bbdccfec8f())

def _copy_1b8545de27067a(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_280077____a47579be3d(_copy_c0f300528e1685(value._read(0), deep), _copy_21a8bbdccfec8f(value._read(1), deep))

def _store_1b8545de27067a(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_280077____a47579be3d):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_1b8545de27067a(left, right):
    return _equal_c0f300528e1685(left._read(0), right._read(0)) and _equal_21a8bbdccfec8f(left._read(1), right._read(1))

def _zero_b0c2359f40f8b4():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4643____7b3b00602c(_zero_1aae260824799b(), _zero_1aae260824799b(), _zero_1aae260824799b(), _zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_b0c2359f40f8b4(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4643____7b3b00602c(_copy_1aae260824799b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_1aae260824799b(value._read(2), deep), _copy_1aae260824799b(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_b0c2359f40f8b4(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4643____7b3b00602c):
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
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    previous._write(2, _store_1aae260824799b(previous._peek(2), field2))
    previous._write(3, _store_1aae260824799b(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    return previous

def _equal_b0c2359f40f8b4(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_1aae260824799b(left._read(2), right._read(2)) and _equal_1aae260824799b(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_a4be8eff6d759a():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13400____81b38ab16e(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6())

def _copy_a4be8eff6d759a(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13400____81b38ab16e(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_f1ca25e7a6e0a6(value._read(5), deep))

def _store_a4be8eff6d759a(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13400____81b38ab16e):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_a4be8eff6d759a(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_f1ca25e7a6e0a6(left._read(5), right._read(5))

def _zero_98bfeb38f85288():
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssData_317____200f4f825d(_zero_822286924622d3())

def _copy_98bfeb38f85288(value, deep=False):
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssData_317____200f4f825d(_copy_822286924622d3(value._read(0), deep))

def _store_98bfeb38f85288(previous, value):
    if not isinstance(previous, unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssData_317____200f4f825d):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_98bfeb38f85288(left, right):
    return _equal_822286924622d3(left._read(0), right._read(0))

def _zero_d8edf89ec4c7f9():
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssNode_222____d02483c93a(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_be596f1864d39b())

def _copy_d8edf89ec4c7f9(value, deep=False):
    return unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssNode_222____d02483c93a(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_be596f1864d39b(value._read(4), deep))

def _store_d8edf89ec4c7f9(previous, value):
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

def _equal_d8edf89ec4c7f9(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_be596f1864d39b(left._read(4), right._read(4))

def _zero_cf1ebdf3bb66eb():
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f())

def _copy_cf1ebdf3bb66eb(value, deep=False):
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_cf1ebdf3bb66eb(previous, value):
    if not isinstance(previous, unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_cf1ebdf3bb66eb(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_6b69a91fb72bb8():
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(_zero_c4c6dfa582008f(), _zero_23b06f490e6fa7())

def _copy_6b69a91fb72bb8(value, deep=False):
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(_copy_c4c6dfa582008f(value._read(0), deep), _copy_23b06f490e6fa7(value._read(1), deep))

def _store_6b69a91fb72bb8(previous, value):
    if not isinstance(previous, unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_6b69a91fb72bb8(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_23b06f490e6fa7(left._read(1), right._read(1))

def _zero_391112fe7034da():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_zero_36db047ce8050f(), _zero_c4c6dfa582008f(), _zero_4a8100a3c7b3e2(), _zero_9ac46bd487e389())

def _copy_391112fe7034da(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_copy_36db047ce8050f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_4a8100a3c7b3e2(value._read(2), deep), _copy_9ac46bd487e389(value._read(3), deep))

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
    return _equal_36db047ce8050f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_4a8100a3c7b3e2(left._read(2), right._read(2)) and _equal_9ac46bd487e389(left._read(3), right._read(3))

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
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_zero_475ff460d33171(), _zero_1aae260824799b(), _zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_d7ce7730bc1402(), _zero_97ea5c2c70cb8d(), _zero_581dfafa0f836b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_14d64c47cc97dc(), _zero_14d64c47cc97dc(), _zero_5c67a6a7e1010b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_1aae260824799b())

def _copy_d33b500c465e55(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_copy_475ff460d33171(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_1aae260824799b(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_d7ce7730bc1402(value._read(4), deep), _copy_97ea5c2c70cb8d(value._read(5), deep), _copy_581dfafa0f836b(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_cf47aa713f0633(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_14d64c47cc97dc(value._read(10), deep), _copy_14d64c47cc97dc(value._read(11), deep), _copy_5c67a6a7e1010b(value._read(12), deep), _copy_25eaeffadb79e2(value._read(13), deep), _copy_cf47aa713f0633(value._read(14), deep), _copy_cf47aa713f0633(value._read(15), deep), _copy_cf47aa713f0633(value._read(16), deep), _copy_25eaeffadb79e2(value._read(17), deep), _copy_1aae260824799b(value._read(18), deep))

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
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    previous._write(2, _store_1aae260824799b(previous._peek(2), field2))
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
    previous._write(18, _store_1aae260824799b(previous._peek(18), field18))
    return previous

def _equal_d33b500c465e55(left, right):
    return _equal_475ff460d33171(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_1aae260824799b(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_d7ce7730bc1402(left._read(4), right._read(4)) and _equal_97ea5c2c70cb8d(left._read(5), right._read(5)) and _equal_581dfafa0f836b(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_cf47aa713f0633(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_14d64c47cc97dc(left._read(10), right._read(10)) and _equal_14d64c47cc97dc(left._read(11), right._read(11)) and _equal_5c67a6a7e1010b(left._read(12), right._read(12)) and _equal_25eaeffadb79e2(left._read(13), right._read(13)) and _equal_cf47aa713f0633(left._read(14), right._read(14)) and _equal_cf47aa713f0633(left._read(15), right._read(15)) and _equal_cf47aa713f0633(left._read(16), right._read(16)) and _equal_25eaeffadb79e2(left._read(17), right._read(17)) and _equal_1aae260824799b(left._read(18), right._read(18))

def _zero_f1b24fd082e048():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_zero_cf47aa713f0633(), _zero_1aae260824799b())

def _copy_f1b24fd082e048(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_copy_cf47aa713f0633(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep))

def _store_f1b24fd082e048(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    return previous

def _equal_f1b24fd082e048(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1))

def _zero_fdbb9e3bdf5beb():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_zero_1aae260824799b(), _zero_1aae260824799b(), _zero_1aae260824799b())

def _copy_fdbb9e3bdf5beb(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_copy_1aae260824799b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_1aae260824799b(value._read(2), deep))

def _store_fdbb9e3bdf5beb(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, _store_1aae260824799b(previous._peek(0), field0))
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    previous._write(2, _store_1aae260824799b(previous._peek(2), field2))
    return previous

def _equal_fdbb9e3bdf5beb(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_1aae260824799b(left._read(2), right._read(2))

def _zero_f046bfc97db081():
    return None

def _copy_f046bfc97db081(value, deep=False):
    return value

def _store_f046bfc97db081(previous, value):
    return value

def _equal_f046bfc97db081(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_eacdeeaa4d7191():
    return None

def _copy_eacdeeaa4d7191(value, deep=False):
    return value

def _store_eacdeeaa4d7191(previous, value):
    return value

def _equal_eacdeeaa4d7191(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a42bec0d051419():
    return None

def _copy_a42bec0d051419(value, deep=False):
    return value

def _store_a42bec0d051419(previous, value):
    return value

def _equal_a42bec0d051419(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0b5cb44981a973():
    return None

def _copy_0b5cb44981a973(value, deep=False):
    return value

def _store_0b5cb44981a973(previous, value):
    return value

def _equal_0b5cb44981a973(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_689ea360522c27():
    return None

def _copy_689ea360522c27(value, deep=False):
    return value

def _store_689ea360522c27(previous, value):
    return value

def _equal_689ea360522c27(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6b7cf45a000a3e():
    return None

def _copy_6b7cf45a000a3e(value, deep=False):
    return value

def _store_6b7cf45a000a3e(previous, value):
    return value

def _equal_6b7cf45a000a3e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c4870fc2c68ee8():
    return None

def _copy_c4870fc2c68ee8(value, deep=False):
    return value

def _store_c4870fc2c68ee8(previous, value):
    return value

def _equal_c4870fc2c68ee8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8e1acdcdb24322():
    return None

def _copy_8e1acdcdb24322(value, deep=False):
    return value

def _store_8e1acdcdb24322(previous, value):
    return value

def _equal_8e1acdcdb24322(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_87301ced762367():
    return None

def _copy_87301ced762367(value, deep=False):
    return value

def _store_87301ced762367(previous, value):
    return value

def _equal_87301ced762367(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8e7c67a7aa86ae():
    return None

def _copy_8e7c67a7aa86ae(value, deep=False):
    return value

def _store_8e7c67a7aa86ae(previous, value):
    return value

def _equal_8e7c67a7aa86ae(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2b58a4d903e829():
    return None

def _copy_2b58a4d903e829(value, deep=False):
    return value

def _store_2b58a4d903e829(previous, value):
    return value

def _equal_2b58a4d903e829(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_829c70408e4f55():
    return None

def _copy_829c70408e4f55(value, deep=False):
    return value

def _store_829c70408e4f55(previous, value):
    return value

def _equal_829c70408e4f55(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_de778f8724e7c6():
    return None

def _copy_de778f8724e7c6(value, deep=False):
    return value

def _store_de778f8724e7c6(previous, value):
    return value

def _equal_de778f8724e7c6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b0d92f9ec195af():
    return None

def _copy_b0d92f9ec195af(value, deep=False):
    return value

def _store_b0d92f9ec195af(previous, value):
    return value

def _equal_b0d92f9ec195af(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_42210752dc2ef4():
    return None

def _copy_42210752dc2ef4(value, deep=False):
    return value

def _store_42210752dc2ef4(previous, value):
    return value

def _equal_42210752dc2ef4(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c1963a12380b84():
    return None

def _copy_c1963a12380b84(value, deep=False):
    return value

def _store_c1963a12380b84(previous, value):
    return value

def _equal_c1963a12380b84(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bec368bd94d62d():
    return None

def _copy_bec368bd94d62d(value, deep=False):
    return value

def _store_bec368bd94d62d(previous, value):
    return value

def _equal_bec368bd94d62d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_33f7aa8cda67f3():
    return None

def _copy_33f7aa8cda67f3(value, deep=False):
    return value

def _store_33f7aa8cda67f3(previous, value):
    return value

def _equal_33f7aa8cda67f3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_255590353dd5d2():
    return None

def _copy_255590353dd5d2(value, deep=False):
    return value

def _store_255590353dd5d2(previous, value):
    return value

def _equal_255590353dd5d2(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c80c0c2b55710e():
    return None

def _copy_c80c0c2b55710e(value, deep=False):
    return value

def _store_c80c0c2b55710e(previous, value):
    return value

def _equal_c80c0c2b55710e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ee94162e827f76():
    return None

def _copy_ee94162e827f76(value, deep=False):
    return value

def _store_ee94162e827f76(previous, value):
    return value

def _equal_ee94162e827f76(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f1659f68e00f17():
    return None

def _copy_f1659f68e00f17(value, deep=False):
    return value

def _store_f1659f68e00f17(previous, value):
    return value

def _equal_f1659f68e00f17(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1b2e42a91c87d5():
    return None

def _copy_1b2e42a91c87d5(value, deep=False):
    return value

def _store_1b2e42a91c87d5(previous, value):
    return value

def _equal_1b2e42a91c87d5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_24c1874357ce3b():
    return None

def _copy_24c1874357ce3b(value, deep=False):
    return value

def _store_24c1874357ce3b(previous, value):
    return value

def _equal_24c1874357ce3b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_aeaec51e35d95d():
    return None

def _copy_aeaec51e35d95d(value, deep=False):
    return value

def _store_aeaec51e35d95d(previous, value):
    return value

def _equal_aeaec51e35d95d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5efe15bebba159():
    return None

def _copy_5efe15bebba159(value, deep=False):
    return value

def _store_5efe15bebba159(previous, value):
    return value

def _equal_5efe15bebba159(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_59619313b86c8f():
    return None

def _copy_59619313b86c8f(value, deep=False):
    return value

def _store_59619313b86c8f(previous, value):
    return value

def _equal_59619313b86c8f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_dd002fec134a8f():
    return None

def _copy_dd002fec134a8f(value, deep=False):
    return value

def _store_dd002fec134a8f(previous, value):
    return value

def _equal_dd002fec134a8f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7e833a7985c0f6():
    return None

def _copy_7e833a7985c0f6(value, deep=False):
    return value

def _store_7e833a7985c0f6(previous, value):
    return value

def _equal_7e833a7985c0f6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2563c2a397c4ac():
    return None

def _copy_2563c2a397c4ac(value, deep=False):
    return value

def _store_2563c2a397c4ac(previous, value):
    return value

def _equal_2563c2a397c4ac(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8e6d7e610a2e53():
    return None

def _copy_8e6d7e610a2e53(value, deep=False):
    return value

def _store_8e6d7e610a2e53(previous, value):
    return value

def _equal_8e6d7e610a2e53(left, right):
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

def _zero_a446f50c91a1a6():
    return None

def _copy_a446f50c91a1a6(value, deep=False):
    return value

def _store_a446f50c91a1a6(previous, value):
    return value

def _equal_a446f50c91a1a6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_27cd7051421fce():
    return None

def _copy_27cd7051421fce(value, deep=False):
    return value

def _store_27cd7051421fce(previous, value):
    return value

def _equal_27cd7051421fce(left, right):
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

def _zero_c6ead18a6f32c4():
    return None

def _copy_c6ead18a6f32c4(value, deep=False):
    return value

def _store_c6ead18a6f32c4(previous, value):
    return value

def _equal_c6ead18a6f32c4(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f2f00db82a41ab():
    return None

def _copy_f2f00db82a41ab(value, deep=False):
    return value

def _store_f2f00db82a41ab(previous, value):
    return value

def _equal_f2f00db82a41ab(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e8d5e65a1384c3():
    return None

def _copy_e8d5e65a1384c3(value, deep=False):
    return value

def _store_e8d5e65a1384c3(previous, value):
    return value

def _equal_e8d5e65a1384c3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_64335ca40b48de():
    return None

def _copy_64335ca40b48de(value, deep=False):
    return value

def _store_64335ca40b48de(previous, value):
    return value

def _equal_64335ca40b48de(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_64d9a8d015e518():
    return None

def _copy_64d9a8d015e518(value, deep=False):
    return value

def _store_64d9a8d015e518(previous, value):
    return value

def _equal_64d9a8d015e518(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_270df70fcdffa4():
    return None

def _copy_270df70fcdffa4(value, deep=False):
    return value

def _store_270df70fcdffa4(previous, value):
    return value

def _equal_270df70fcdffa4(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fae1c5515968f0():
    return None

def _copy_fae1c5515968f0(value, deep=False):
    return value

def _store_fae1c5515968f0(previous, value):
    return value

def _equal_fae1c5515968f0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_332b333703e17e():
    return None

def _copy_332b333703e17e(value, deep=False):
    return value

def _store_332b333703e17e(previous, value):
    return value

def _equal_332b333703e17e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_15d0552dfe07a7():
    return None

def _copy_15d0552dfe07a7(value, deep=False):
    return value

def _store_15d0552dfe07a7(previous, value):
    return value

def _equal_15d0552dfe07a7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_822286924622d3():
    return None

def _copy_822286924622d3(value, deep=False):
    return value

def _store_822286924622d3(previous, value):
    return value

def _equal_822286924622d3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_23b06f490e6fa7():
    return None

def _copy_23b06f490e6fa7(value, deep=False):
    return value

def _store_23b06f490e6fa7(previous, value):
    return value

def _equal_23b06f490e6fa7(left, right):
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

def _zero_28387ed48d2249():
    return _Vector([], 0)

def _copy_28387ed48d2249(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_7b93b434992665(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_28387ed48d2249(previous, value):
    return value

def _equal_28387ed48d2249(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_7b93b434992665(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_80e6378522ec83():
    return _Vector([], 0)

def _copy_80e6378522ec83(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1aae260824799b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_80e6378522ec83(previous, value):
    return value

def _equal_80e6378522ec83(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1aae260824799b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_000dcea816cfb9():
    return _Vector([], 0)

def _copy_000dcea816cfb9(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_afa5abcbcc98ed(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_000dcea816cfb9(previous, value):
    return value

def _equal_000dcea816cfb9(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_afa5abcbcc98ed(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_e714e243e66c20():
    return _Vector([], 0)

def _copy_e714e243e66c20(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_a42bec0d051419(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_e714e243e66c20(previous, value):
    return value

def _equal_e714e243e66c20(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_a42bec0d051419(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_2c8c7e6f4b4ff8():
    return _Vector([], 0)

def _copy_2c8c7e6f4b4ff8(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_0b5cb44981a973(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_2c8c7e6f4b4ff8(previous, value):
    return value

def _equal_2c8c7e6f4b4ff8(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_0b5cb44981a973(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_2eee1970a1f905():
    return _Vector([], 0)

def _copy_2eee1970a1f905(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c4870fc2c68ee8(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_2eee1970a1f905(previous, value):
    return value

def _equal_2eee1970a1f905(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c4870fc2c68ee8(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_827abe85aced53():
    return _Vector([], 0)

def _copy_827abe85aced53(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_87301ced762367(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_827abe85aced53(previous, value):
    return value

def _equal_827abe85aced53(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_87301ced762367(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_6dcb8bbde933a1():
    return _Vector([], 0)

def _copy_6dcb8bbde933a1(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c80c0c2b55710e(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_6dcb8bbde933a1(previous, value):
    return value

def _equal_6dcb8bbde933a1(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c80c0c2b55710e(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_f0570986976837():
    return _Vector([], 0)

def _copy_f0570986976837(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_5efe15bebba159(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_f0570986976837(previous, value):
    return value

def _equal_f0570986976837(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_5efe15bebba159(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_39eee7b30c8c29():
    return _Vector([], 0)

def _copy_39eee7b30c8c29(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_7e833a7985c0f6(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_39eee7b30c8c29(previous, value):
    return value

def _equal_39eee7b30c8c29(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_7e833a7985c0f6(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_ec24b8da183cd7():
    return _Vector([], 0)

def _copy_ec24b8da183cd7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_2563c2a397c4ac(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ec24b8da183cd7(previous, value):
    return value

def _equal_ec24b8da183cd7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_2563c2a397c4ac(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_c0f300528e1685():
    return None

def _copy_c0f300528e1685(value, deep=False):
    return value

def _store_c0f300528e1685(previous, value):
    return value

def _equal_c0f300528e1685(left, right):
    return left == right

def _zero_21a8bbdccfec8f():
    return None

def _copy_21a8bbdccfec8f(value, deep=False):
    return value

def _store_21a8bbdccfec8f(previous, value):
    return value

def _equal_21a8bbdccfec8f(left, right):
    return left == right
