from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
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

def _zero_d460dbb98ef56c():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(0, [_Cell(_zero_e8b439e2c6fdb3()), _Cell(_zero_cf47aa713f0633())])

def _copy_d460dbb98ef56c(value, deep=False):
    if value.tag == 0:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(0, [_Cell(_copy_e8b439e2c6fdb3(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(1, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(2, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _store_d460dbb98ef56c(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_e8b439e2c6fdb3(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_d460dbb98ef56c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_e8b439e2c6fdb3(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 1:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_74df16a05126fa():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(0, [_Cell(_zero_e8b439e2c6fdb3())])

def _copy_74df16a05126fa(value, deep=False):
    if value.tag == 0:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(0, [_Cell(_copy_e8b439e2c6fdb3(value.cells[0].get(), deep))])
    if value.tag == 1:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(1, [_Cell(_copy_e8b439e2c6fdb3(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(2, [_Cell(_copy_d460dbb98ef56c(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(3, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _store_74df16a05126fa(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_e8b439e2c6fdb3(previous.cells[0].value, values[0])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_e8b439e2c6fdb3(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_d460dbb98ef56c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_74df16a05126fa(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_e8b439e2c6fdb3(left.cells[0].get(), right.cells[0].get())
    if left.tag == 1:
        return _equal_e8b439e2c6fdb3(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_d460dbb98ef56c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_798546d244897c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])

def _copy_798546d244897c(value, deep=False):
    if value.tag == 0:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(1, [_Cell(_copy_e90a9fe5ca2f8a(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(2, [_Cell(_copy_b586b6a02d8cef(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(3, [_Cell(_copy_b59292a39d8b23(value.cells[0].get(), deep)), _Cell(_copy_d342069ceb08bf(value.cells[1].get(), deep)), _Cell(_copy_8f80210e5a7e19(value.cells[2].get(), deep))])
    if value.tag == 4:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep))])
    if value.tag == 5:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_4b41d0d20a941f(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(6, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep)), _Cell(_copy_37f69ecb266d05(value.cells[1].get(), deep)), _Cell(_copy_b59292a39d8b23(value.cells[2].get(), deep))])
    if value.tag == 7:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep))])
    if value.tag == 8:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 9:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(9, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep))])
    if value.tag == 10:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 11:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(11, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep)), _Cell(_copy_37f69ecb266d05(value.cells[2].get(), deep))])
    if value.tag == 12:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(12, [])
    if value.tag == 13:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(13, [])
    if value.tag == 14:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(14, [_Cell(_copy_9cc58b554ea2f6(value.cells[0].get(), deep))])
    if value.tag == 15:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(15, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_37f69ecb266d05(value.cells[3].get(), deep))])
    if value.tag == 16:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(16, [_Cell(_copy_f785c36c5087bc(value.cells[0].get(), deep)), _Cell(_copy_3c73d214df0c8a(value.cells[1].get(), deep)), _Cell(_copy_b664b4a9476ced(value.cells[2].get(), deep)), _Cell(_copy_141885695f4d02(value.cells[3].get(), deep)), _Cell(_copy_fb1ecca5b0f295(value.cells[4].get(), deep))])
    if value.tag == 17:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(17, [_Cell(_copy_b1fb0c471b3455(value.cells[0].get(), deep))])
    if value.tag == 18:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(18, [_Cell(_copy_b1fb0c471b3455(value.cells[0].get(), deep))])
    if value.tag == 19:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(19, [_Cell(_copy_1209208628ea17(value.cells[0].get(), deep))])
    if value.tag == 20:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(20, [_Cell(_copy_1209208628ea17(value.cells[0].get(), deep))])
    if value.tag == 21:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(21, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep))])
    if value.tag == 22:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(22, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_8dc6438624f5a9(value.cells[2].get(), deep))])
    if value.tag == 23:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(23, [_Cell(_copy_47a1f745fe2001(value.cells[0].get(), deep))])
    if value.tag == 24:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(24, [_Cell(_copy_9cbee93de168dd(value.cells[0].get(), deep))])
    if value.tag == 25:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(25, [])
    if value.tag == 26:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(26, [_Cell(_copy_d203849d7c71a2(value.cells[0].get(), deep))])
    if value.tag == 27:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(27, [_Cell(_copy_0e52a8964e383c(value.cells[0].get(), deep))])
    if value.tag == 28:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(28, [_Cell(_copy_c7abda3fd871bf(value.cells[0].get(), deep))])
    if value.tag == 29:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(29, [_Cell(_copy_0af296472ce24c(value.cells[0].get(), deep))])
    if value.tag == 30:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(30, [_Cell(_copy_158d49c21263b1(value.cells[0].get(), deep))])
    if value.tag == 31:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(31, [_Cell(_copy_73f6e78aeb9811(value.cells[0].get(), deep))])
    if value.tag == 32:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(32, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[3].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[4].get(), deep)), _Cell(_copy_b59292a39d8b23(value.cells[5].get(), deep))])
    if value.tag == 33:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(33, [_Cell(_copy_9cc58b554ea2f6(value.cells[0].get(), deep)), _Cell(_copy_477cc2338fb90c(value.cells[1].get(), deep))])
    if value.tag == 34:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(34, [])
    if value.tag == 35:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(35, [])
    raise RuntimeError('invalid enumeration tag')

def _store_798546d244897c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_e90a9fe5ca2f8a(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_b586b6a02d8cef(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_b59292a39d8b23(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d342069ceb08bf(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_8f80210e5a7e19(previous.cells[2].value, values[2])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_4b41d0d20a941f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 6:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_37f69ecb266d05(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_b59292a39d8b23(previous.cells[2].value, values[2])
        return previous
    if value.tag == 7:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        return previous
    if value.tag == 8:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        return previous
    if value.tag == 9:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        return previous
    if value.tag == 10:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_9cbee93de168dd(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 11:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_37f69ecb266d05(previous.cells[2].value, values[2])
        return previous
    if value.tag == 12:
        return previous
    if value.tag == 13:
        return previous
    if value.tag == 14:
        previous.cells[0].value = _store_9cc58b554ea2f6(previous.cells[0].value, values[0])
        return previous
    if value.tag == 15:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_25eaeffadb79e2(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_37f69ecb266d05(previous.cells[3].value, values[3])
        return previous
    if value.tag == 16:
        previous.cells[0].value = _store_f785c36c5087bc(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_3c73d214df0c8a(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_b664b4a9476ced(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_141885695f4d02(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_fb1ecca5b0f295(previous.cells[4].value, values[4])
        return previous
    if value.tag == 17:
        previous.cells[0].value = _store_b1fb0c471b3455(previous.cells[0].value, values[0])
        return previous
    if value.tag == 18:
        previous.cells[0].value = _store_b1fb0c471b3455(previous.cells[0].value, values[0])
        return previous
    if value.tag == 19:
        previous.cells[0].value = _store_1209208628ea17(previous.cells[0].value, values[0])
        return previous
    if value.tag == 20:
        previous.cells[0].value = _store_1209208628ea17(previous.cells[0].value, values[0])
        return previous
    if value.tag == 21:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        return previous
    if value.tag == 22:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_8dc6438624f5a9(previous.cells[2].value, values[2])
        return previous
    if value.tag == 23:
        previous.cells[0].value = _store_47a1f745fe2001(previous.cells[0].value, values[0])
        return previous
    if value.tag == 24:
        previous.cells[0].value = _store_9cbee93de168dd(previous.cells[0].value, values[0])
        return previous
    if value.tag == 25:
        return previous
    if value.tag == 26:
        previous.cells[0].value = _store_d203849d7c71a2(previous.cells[0].value, values[0])
        return previous
    if value.tag == 27:
        previous.cells[0].value = _store_0e52a8964e383c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 28:
        previous.cells[0].value = _store_c7abda3fd871bf(previous.cells[0].value, values[0])
        return previous
    if value.tag == 29:
        previous.cells[0].value = _store_0af296472ce24c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 30:
        previous.cells[0].value = _store_158d49c21263b1(previous.cells[0].value, values[0])
        return previous
    if value.tag == 31:
        previous.cells[0].value = _store_73f6e78aeb9811(previous.cells[0].value, values[0])
        return previous
    if value.tag == 32:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_f1ca25e7a6e0a6(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_25eaeffadb79e2(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_f1ca25e7a6e0a6(previous.cells[4].value, values[4])
        previous.cells[5].value = _store_b59292a39d8b23(previous.cells[5].value, values[5])
        return previous
    if value.tag == 33:
        previous.cells[0].value = _store_9cc58b554ea2f6(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_477cc2338fb90c(previous.cells[1].value, values[1])
        return previous
    if value.tag == 34:
        return previous
    if value.tag == 35:
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_798546d244897c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_e90a9fe5ca2f8a(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_b586b6a02d8cef(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_b59292a39d8b23(left.cells[0].get(), right.cells[0].get()) and _equal_d342069ceb08bf(left.cells[1].get(), right.cells[1].get()) and _equal_8f80210e5a7e19(left.cells[2].get(), right.cells[2].get())
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_4b41d0d20a941f(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 6:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get()) and _equal_37f69ecb266d05(left.cells[1].get(), right.cells[1].get()) and _equal_b59292a39d8b23(left.cells[2].get(), right.cells[2].get())
    if left.tag == 7:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get())
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get())
    if left.tag == 9:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get())
    if left.tag == 10:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get()) and _equal_9cbee93de168dd(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 11:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get()) and _equal_37f69ecb266d05(left.cells[2].get(), right.cells[2].get())
    if left.tag == 12:
        return True
    if left.tag == 13:
        return True
    if left.tag == 14:
        return _equal_9cc58b554ea2f6(left.cells[0].get(), right.cells[0].get())
    if left.tag == 15:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_25eaeffadb79e2(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_37f69ecb266d05(left.cells[3].get(), right.cells[3].get())
    if left.tag == 16:
        return _equal_f785c36c5087bc(left.cells[0].get(), right.cells[0].get()) and _equal_3c73d214df0c8a(left.cells[1].get(), right.cells[1].get()) and _equal_b664b4a9476ced(left.cells[2].get(), right.cells[2].get()) and _equal_141885695f4d02(left.cells[3].get(), right.cells[3].get()) and _equal_fb1ecca5b0f295(left.cells[4].get(), right.cells[4].get())
    if left.tag == 17:
        return _equal_b1fb0c471b3455(left.cells[0].get(), right.cells[0].get())
    if left.tag == 18:
        return _equal_b1fb0c471b3455(left.cells[0].get(), right.cells[0].get())
    if left.tag == 19:
        return _equal_1209208628ea17(left.cells[0].get(), right.cells[0].get())
    if left.tag == 20:
        return _equal_1209208628ea17(left.cells[0].get(), right.cells[0].get())
    if left.tag == 21:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get())
    if left.tag == 22:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_8dc6438624f5a9(left.cells[2].get(), right.cells[2].get())
    if left.tag == 23:
        return _equal_47a1f745fe2001(left.cells[0].get(), right.cells[0].get())
    if left.tag == 24:
        return _equal_9cbee93de168dd(left.cells[0].get(), right.cells[0].get())
    if left.tag == 25:
        return True
    if left.tag == 26:
        return _equal_d203849d7c71a2(left.cells[0].get(), right.cells[0].get())
    if left.tag == 27:
        return _equal_0e52a8964e383c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 28:
        return _equal_c7abda3fd871bf(left.cells[0].get(), right.cells[0].get())
    if left.tag == 29:
        return _equal_0af296472ce24c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 30:
        return _equal_158d49c21263b1(left.cells[0].get(), right.cells[0].get())
    if left.tag == 31:
        return _equal_73f6e78aeb9811(left.cells[0].get(), right.cells[0].get())
    if left.tag == 32:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_f1ca25e7a6e0a6(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_25eaeffadb79e2(left.cells[3].get(), right.cells[3].get()) and _equal_f1ca25e7a6e0a6(left.cells[4].get(), right.cells[4].get()) and _equal_b59292a39d8b23(left.cells[5].get(), right.cells[5].get())
    if left.tag == 33:
        return _equal_9cc58b554ea2f6(left.cells[0].get(), right.cells[0].get()) and _equal_477cc2338fb90c(left.cells[1].get(), right.cells[1].get())
    if left.tag == 34:
        return True
    if left.tag == 35:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_477cc2338fb90c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5._empty_0

def _copy_477cc2338fb90c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5(0, [])
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5(1, [_Cell(_copy_03082cd43c7d40(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_477cc2338fb90c(value, operands):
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

def _store_477cc2338fb90c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_477cc2338fb90c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_03082cd43c7d40(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_37f69ecb266d05():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0

def _copy_37f69ecb266d05(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 7:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(0, [])
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(1, [])
    if value.tag == 2:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 5:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(5, [_Cell(_copy_e5d932870930c8(value.cells[0].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, [_Cell(_copy_d640d2fd986654(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_37f69ecb266d05(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 7:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b1, 0b1,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b1, 0b1,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0b1, 0b1,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_37f69ecb266d05(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_37f69ecb266d05(left, right):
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
        return _equal_e5d932870930c8(left._read(0), right._read(0))
    if left.tag == 6:
        return _equal_d640d2fd986654(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_8c7fb0d0e310fd():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa._empty_0

def _copy_8c7fb0d0e310fd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa(0, [])
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8c7fb0d0e310fd(value, operands):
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

def _store_8c7fb0d0e310fd(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8c7fb0d0e310fd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_8edacc524fdf4c():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(0, [_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_4522b1b808837b())])

def _copy_8edacc524fdf4c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 5:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(0, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_4522b1b808837b(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(1, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[2].get(), deep)), _Cell(_copy_8b5e6c3cf09826(value.cells[3].get(), deep))])
    if value.tag == 2:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(2, [_Cell(_copy_8b5e6c3cf09826(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(3, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_8b5e6c3cf09826(value.cells[1].get(), deep))])
    if value.tag == 4:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(4, [_Cell(_copy_c2503d5d91db96(value.cells[0].get(), deep)), _Cell(_copy_79bfff66a90146(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8edacc524fdf4c(value, operands):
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

def _store_8edacc524fdf4c(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8edacc524fdf4c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_4522b1b808837b(left._read(1), right._read(1))
    if left.tag == 1:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_8b5e6c3cf09826(left._read(3), right._read(3))
    if left.tag == 2:
        return _equal_8b5e6c3cf09826(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_8b5e6c3cf09826(left._read(1), right._read(1))
    if left.tag == 4:
        return _equal_c2503d5d91db96(left._read(0), right._read(0)) and _equal_79bfff66a90146(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_cf47aa713f0633():
    return 0.0

def _copy_cf47aa713f0633(value, deep=False):
    return value

def _store_cf47aa713f0633(previous, value):
    return value

def _equal_cf47aa713f0633(left, right):
    return left == right

def _zero_ac3b5d2b54f94f():
    return None

def _copy_ac3b5d2b54f94f(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_ac3b5d2b54f94f(previous, value):
    return value

def _equal_ac3b5d2b54f94f(left, right):
    return left == right

def _zero_141885695f4d02():
    return None

def _copy_141885695f4d02(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_141885695f4d02(previous, value):
    return value

def _equal_141885695f4d02(left, right):
    return left == right

def _zero_03082cd43c7d40():
    return None

def _copy_03082cd43c7d40(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_03082cd43c7d40(previous, value):
    return value

def _equal_03082cd43c7d40(left, right):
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

def _zero_79bfff66a90146():
    return None

def _copy_79bfff66a90146(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_79bfff66a90146(previous, value):
    return value

def _equal_79bfff66a90146(left, right):
    return left == right

def _zero_3c5bf3e2405a53():
    return None

def _copy_3c5bf3e2405a53(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3c5bf3e2405a53(previous, value):
    return value

def _equal_3c5bf3e2405a53(left, right):
    return left == right

def _zero_8b5e6c3cf09826():
    return None

def _copy_8b5e6c3cf09826(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_8b5e6c3cf09826(previous, value):
    return value

def _equal_8b5e6c3cf09826(left, right):
    return left == right

def _zero_11d424775fb43b():
    return None

def _copy_11d424775fb43b(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_11d424775fb43b(previous, value):
    return value

def _equal_11d424775fb43b(left, right):
    return left == right

def _zero_10ef08b46876e9():
    return None

def _copy_10ef08b46876e9(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_10ef08b46876e9(previous, value):
    return value

def _equal_10ef08b46876e9(left, right):
    return left == right

def _zero_45540483443350():
    return None

def _copy_45540483443350(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_45540483443350(previous, value):
    return value

def _equal_45540483443350(left, right):
    return left == right

def _zero_fb1ecca5b0f295():
    return None

def _copy_fb1ecca5b0f295(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_fb1ecca5b0f295(previous, value):
    return value

def _equal_fb1ecca5b0f295(left, right):
    return left == right

def _zero_4b41d0d20a941f():
    return None

def _copy_4b41d0d20a941f(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_4b41d0d20a941f(previous, value):
    return value

def _equal_4b41d0d20a941f(left, right):
    return left == right

def _zero_3c73d214df0c8a():
    return None

def _copy_3c73d214df0c8a(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3c73d214df0c8a(previous, value):
    return value

def _equal_3c73d214df0c8a(left, right):
    return left == right

def _zero_9cbee93de168dd():
    return None

def _copy_9cbee93de168dd(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9cbee93de168dd(previous, value):
    return value

def _equal_9cbee93de168dd(left, right):
    return left == right

def _zero_b664b4a9476ced():
    return None

def _copy_b664b4a9476ced(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_b664b4a9476ced(previous, value):
    return value

def _equal_b664b4a9476ced(left, right):
    return left == right

def _zero_9cc58b554ea2f6():
    return None

def _copy_9cc58b554ea2f6(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9cc58b554ea2f6(previous, value):
    return value

def _equal_9cc58b554ea2f6(left, right):
    return left == right

def _zero_f785c36c5087bc():
    return None

def _copy_f785c36c5087bc(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_f785c36c5087bc(previous, value):
    return value

def _equal_f785c36c5087bc(left, right):
    return left == right

def _zero_299b97834cee8d():
    return None

def _copy_299b97834cee8d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_299b97834cee8d(previous, value):
    return value

def _equal_299b97834cee8d(left, right):
    return left == right

def _zero_e8b439e2c6fdb3():
    return None

def _copy_e8b439e2c6fdb3(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_e8b439e2c6fdb3(previous, value):
    return value

def _equal_e8b439e2c6fdb3(left, right):
    return left == right

def _zero_53f6126df9a147():
    return None

def _copy_53f6126df9a147(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_53f6126df9a147(previous, value):
    return value

def _equal_53f6126df9a147(left, right):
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

def _zero_a85e8a719869a4():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1346____d85c7a4c29(_zero_c4c6dfa582008f(), _zero_b59292a39d8b23())

def _copy_a85e8a719869a4(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1346____d85c7a4c29(_copy_c4c6dfa582008f(value._read(0), deep), _copy_b59292a39d8b23(value._read(1), deep))

def _store_a85e8a719869a4(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1346____d85c7a4c29):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_a85e8a719869a4(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_b59292a39d8b23(left._read(1), right._read(1))

def _zero_9336703ea6b5cd():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_617____f1416d2860(_zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_9336703ea6b5cd(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_617____f1416d2860(_copy_37f69ecb266d05(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep))

def _store_9336703ea6b5cd(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_617____f1416d2860):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_9336703ea6b5cd(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3))

def _zero_46b7cd565f2297():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_1798____317161c2bb(_zero_01d625b4853fd3(), _zero_2256a303868aa3(), _zero_37f69ecb266d05(), _zero_b59292a39d8b23(), _zero_e8b439e2c6fdb3(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_973794916a8315(), _zero_f60cf286594b1b(), _zero_22d20f53c29d04(), _zero_f5c9c479414b20())

def _copy_46b7cd565f2297(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_1798____317161c2bb(_copy_01d625b4853fd3(value._read(0), deep), _copy_2256a303868aa3(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep), _copy_b59292a39d8b23(value._read(3), deep), _copy_e8b439e2c6fdb3(value._read(4), deep), _copy_37f69ecb266d05(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_973794916a8315(value._read(9), deep), _copy_f60cf286594b1b(value._read(10), deep), _copy_22d20f53c29d04(value._read(11), deep), _copy_f5c9c479414b20(value._read(12), deep))

def _store_46b7cd565f2297(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_1798____317161c2bb):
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
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, _store_37f69ecb266d05(previous._peek(5), field5))
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_46b7cd565f2297(left, right):
    return _equal_01d625b4853fd3(left._read(0), right._read(0)) and _equal_2256a303868aa3(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2)) and _equal_b59292a39d8b23(left._read(3), right._read(3)) and _equal_e8b439e2c6fdb3(left._read(4), right._read(4)) and _equal_37f69ecb266d05(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_973794916a8315(left._read(9), right._read(9)) and _equal_f60cf286594b1b(left._read(10), right._read(10)) and _equal_22d20f53c29d04(left._read(11), right._read(11)) and _equal_f5c9c479414b20(left._read(12), right._read(12))

def _zero_90b529ceabaeb8():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1289____455e34add7(_zero_c4c6dfa582008f(), _zero_1ccc953a6d2e7d())

def _copy_90b529ceabaeb8(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1289____455e34add7(_copy_c4c6dfa582008f(value._read(0), deep), _copy_1ccc953a6d2e7d(value._read(1), deep))

def _store_90b529ceabaeb8(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1289____455e34add7):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_90b529ceabaeb8(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_1ccc953a6d2e7d(left._read(1), right._read(1))

def _zero_de2ff7e319ec60():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_11580____7c46eda274(_zero_b59292a39d8b23(), _zero_b59292a39d8b23(), _zero_d342069ceb08bf(), _zero_cf47aa713f0633())

def _copy_de2ff7e319ec60(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_11580____7c46eda274(_copy_b59292a39d8b23(value._read(0), deep), _copy_b59292a39d8b23(value._read(1), deep), _copy_d342069ceb08bf(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_de2ff7e319ec60(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_11580____7c46eda274):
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

def _equal_de2ff7e319ec60(left, right):
    return _equal_b59292a39d8b23(left._read(0), right._read(0)) and _equal_b59292a39d8b23(left._read(1), right._read(1)) and _equal_d342069ceb08bf(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_a1f8ca25e5019d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_7210____77e855faa1(_zero_c4c6dfa582008f(), _zero_79bfff66a90146(), _zero_9cc58b554ea2f6(), _zero_25eaeffadb79e2())

def _copy_a1f8ca25e5019d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_7210____77e855faa1(_copy_c4c6dfa582008f(value._read(0), deep), _copy_79bfff66a90146(value._read(1), deep), _copy_9cc58b554ea2f6(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_a1f8ca25e5019d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_7210____77e855faa1):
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

def _equal_a1f8ca25e5019d(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_79bfff66a90146(left._read(1), right._read(1)) and _equal_9cc58b554ea2f6(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_330a4dda53647f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_330a4dda53647f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_330a4dda53647f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e):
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

def _equal_330a4dda53647f(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_490934ae548bd5():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_7922___3a7c5bfae7(_zero_37f69ecb266d05(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_490934ae548bd5(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_7922___3a7c5bfae7(_copy_37f69ecb266d05(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_490934ae548bd5(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_7922___3a7c5bfae7):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_490934ae548bd5(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_3a714b18924546():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_6827____5574424a25(_zero_cf47aa713f0633())

def _copy_3a714b18924546(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_6827____5574424a25(_copy_cf47aa713f0633(value._read(0), deep))

def _store_3a714b18924546(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_6827____5574424a25):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_3a714b18924546(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_7e8ccef509d6ce():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_10898____bf3d2f12d0(_zero_37f69ecb266d05(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_7e8ccef509d6ce(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_10898____bf3d2f12d0(_copy_37f69ecb266d05(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_7e8ccef509d6ce(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_10898____bf3d2f12d0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_7e8ccef509d6ce(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_e8f192be1dcfc7():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_8109____f24ffa0703(_zero_37f69ecb266d05(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_37f69ecb266d05())

def _copy_e8f192be1dcfc7(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_8109____f24ffa0703(_copy_37f69ecb266d05(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_37f69ecb266d05(value._read(3), deep))

def _store_e8f192be1dcfc7(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_8109____f24ffa0703):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_37f69ecb266d05(previous._peek(3), field3))
    return previous

def _equal_e8f192be1dcfc7(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_37f69ecb266d05(left._read(3), right._read(3))

def _zero_3dc6d4988f3b7d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(_zero_299b97834cee8d())

def _copy_3dc6d4988f3b7d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(_copy_299b97834cee8d(value._read(0), deep))

def _store_3dc6d4988f3b7d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_3dc6d4988f3b7d(left, right):
    return _equal_299b97834cee8d(left._read(0), right._read(0))

def _zero_197d800ead8657():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_7819____e0222b185a(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2())

def _copy_197d800ead8657(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_7819____e0222b185a(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_197d800ead8657(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_7819____e0222b185a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_197d800ead8657(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_5dc15011815c16():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf(_zero_c4c6dfa582008f(), _zero_79bfff66a90146(), _zero_9ac46bd487e389())

def _copy_5dc15011815c16(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf(_copy_c4c6dfa582008f(value._read(0), deep), _copy_79bfff66a90146(value._read(1), deep), _copy_9ac46bd487e389(value._read(2), deep))

def _store_5dc15011815c16(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_5dc15011815c16(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_79bfff66a90146(left._read(1), right._read(1)) and _equal_9ac46bd487e389(left._read(2), right._read(2))

def _zero_b048d79f9e7091():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_2403____dcfb38f0d8(_zero_37f69ecb266d05(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c80e8157e76156(), _zero_8c7fb0d0e310fd(), _zero_798546d244897c(), _zero_37f69ecb266d05(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_f1ca25e7a6e0a6(), _zero_b59292a39d8b23())

def _copy_b048d79f9e7091(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_2403____dcfb38f0d8(_copy_37f69ecb266d05(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_c80e8157e76156(value._read(3), deep), _copy_8c7fb0d0e310fd(value._read(4), deep), _copy_798546d244897c(value._read(5), deep), _copy_37f69ecb266d05(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep), _copy_c4c6dfa582008f(value._read(10), deep), _copy_f1ca25e7a6e0a6(value._read(11), deep), _copy_b59292a39d8b23(value._read(12), deep))

def _store_b048d79f9e7091(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_2403____dcfb38f0d8):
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
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_8c7fb0d0e310fd(previous._peek(4), field4))
    previous._write(5, _store_798546d244897c(previous._peek(5), field5))
    previous._write(6, _store_37f69ecb266d05(previous._peek(6), field6))
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_b048d79f9e7091(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_c80e8157e76156(left._read(3), right._read(3)) and _equal_8c7fb0d0e310fd(left._read(4), right._read(4)) and _equal_798546d244897c(left._read(5), right._read(5)) and _equal_37f69ecb266d05(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9)) and _equal_c4c6dfa582008f(left._read(10), right._read(10)) and _equal_f1ca25e7a6e0a6(left._read(11), right._read(11)) and _equal_b59292a39d8b23(left._read(12), right._read(12))

def _zero_5eee0109b14a48():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_7517____a07b7be4cd(_zero_cf47aa713f0633(), _zero_37f69ecb266d05(), _zero_f2f00db82a41ab(), _zero_f2f00db82a41ab(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633())

def _copy_5eee0109b14a48(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_7517____a07b7be4cd(_copy_cf47aa713f0633(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_f2f00db82a41ab(value._read(2), deep), _copy_f2f00db82a41ab(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep))

def _store_5eee0109b14a48(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_7517____a07b7be4cd):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_5eee0109b14a48(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_f2f00db82a41ab(left._read(2), right._read(2)) and _equal_f2f00db82a41ab(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5))

def _zero_51f7e9f862955f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_6873____7bafe7a27a(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_51f7e9f862955f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_6873____7bafe7a27a(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_51f7e9f862955f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_6873____7bafe7a27a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_51f7e9f862955f(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_16b5e38efc2159():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1059____30c445fb40(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_16b5e38efc2159(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1059____30c445fb40(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_16b5e38efc2159(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1059____30c445fb40):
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

def _equal_16b5e38efc2159(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_4bf3d8ceafd7f7():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_202079____c78447dc10(_zero_f85050f5c6145f(), _zero_6fe78ffee1b598())

def _copy_4bf3d8ceafd7f7(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_202079____c78447dc10(_copy_f85050f5c6145f(value._read(0), deep), _copy_6fe78ffee1b598(value._read(1), deep))

def _store_4bf3d8ceafd7f7(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_202079____c78447dc10):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_4bf3d8ceafd7f7(left, right):
    return _equal_f85050f5c6145f(left._read(0), right._read(0)) and _equal_6fe78ffee1b598(left._read(1), right._read(1))

def _zero_cac84073e27d54():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_cac84073e27d54(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep), _copy_37f69ecb266d05(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_cac84073e27d54(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4):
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
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    previous._write(3, _store_37f69ecb266d05(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    return previous

def _equal_cac84073e27d54(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2)) and _equal_37f69ecb266d05(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_7e869526cdcb38():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_11205____99425dad67(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6())

def _copy_7e869526cdcb38(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_11205____99425dad67(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_f1ca25e7a6e0a6(value._read(5), deep))

def _store_7e869526cdcb38(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_11205____99425dad67):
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

def _equal_7e869526cdcb38(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_f1ca25e7a6e0a6(left._read(5), right._read(5))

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

def _zero_0cad53d4e8be65():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_afd4b87a1d(_zero_c2503d5d91db96(), _zero_c4c6dfa582008f(), _zero_79bfff66a90146(), _zero_9ac46bd487e389())

def _copy_0cad53d4e8be65(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_afd4b87a1d(_copy_c2503d5d91db96(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_79bfff66a90146(value._read(2), deep), _copy_9ac46bd487e389(value._read(3), deep))

def _store_0cad53d4e8be65(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_afd4b87a1d):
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

def _equal_0cad53d4e8be65(left, right):
    return _equal_c2503d5d91db96(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_79bfff66a90146(left._read(2), right._read(2)) and _equal_9ac46bd487e389(left._read(3), right._read(3))

def _zero_74ab9c07e1b729():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__46ab90e740(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_8b5e6c3cf09826())

def _copy_74ab9c07e1b729(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__46ab90e740(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_8b5e6c3cf09826(value._read(2), deep))

def _store_74ab9c07e1b729(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__46ab90e740):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_74ab9c07e1b729(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_8b5e6c3cf09826(left._read(2), right._read(2))

def _zero_78b0f485f13875():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_966____3ad8cc173b(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_45540483443350(), _zero_97ea5c2c70cb8d(), _zero_53f6126df9a147(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_5cc40773ccb67e(), _zero_5cc40773ccb67e(), _zero_7a03bdabdabf55(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_37f69ecb266d05())

def _copy_78b0f485f13875(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_966____3ad8cc173b(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_45540483443350(value._read(3), deep), _copy_97ea5c2c70cb8d(value._read(4), deep), _copy_53f6126df9a147(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_cf47aa713f0633(value._read(7), deep), _copy_cf47aa713f0633(value._read(8), deep), _copy_5cc40773ccb67e(value._read(9), deep), _copy_5cc40773ccb67e(value._read(10), deep), _copy_7a03bdabdabf55(value._read(11), deep), _copy_25eaeffadb79e2(value._read(12), deep), _copy_cf47aa713f0633(value._read(13), deep), _copy_cf47aa713f0633(value._read(14), deep), _copy_cf47aa713f0633(value._read(15), deep), _copy_25eaeffadb79e2(value._read(16), deep), _copy_37f69ecb266d05(value._read(17), deep))

def _store_78b0f485f13875(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_966____3ad8cc173b):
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
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, field2)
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
    previous._write(17, _store_37f69ecb266d05(previous._peek(17), field17))
    return previous

def _equal_78b0f485f13875(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_45540483443350(left._read(3), right._read(3)) and _equal_97ea5c2c70cb8d(left._read(4), right._read(4)) and _equal_53f6126df9a147(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_cf47aa713f0633(left._read(7), right._read(7)) and _equal_cf47aa713f0633(left._read(8), right._read(8)) and _equal_5cc40773ccb67e(left._read(9), right._read(9)) and _equal_5cc40773ccb67e(left._read(10), right._read(10)) and _equal_7a03bdabdabf55(left._read(11), right._read(11)) and _equal_25eaeffadb79e2(left._read(12), right._read(12)) and _equal_cf47aa713f0633(left._read(13), right._read(13)) and _equal_cf47aa713f0633(left._read(14), right._read(14)) and _equal_cf47aa713f0633(left._read(15), right._read(15)) and _equal_25eaeffadb79e2(left._read(16), right._read(16)) and _equal_37f69ecb266d05(left._read(17), right._read(17))

def _zero_3864889f99815f():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_957__e22de67d80(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05())

def _copy_3864889f99815f(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_957__e22de67d80(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep))

def _store_3864889f99815f(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_957__e22de67d80):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    return previous

def _equal_3864889f99815f(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2))

def _zero_3a10d93934c13d():
    return None

def _copy_3a10d93934c13d(value, deep=False):
    return value

def _store_3a10d93934c13d(previous, value):
    return value

def _equal_3a10d93934c13d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1ccc953a6d2e7d():
    return None

def _copy_1ccc953a6d2e7d(value, deep=False):
    return value

def _store_1ccc953a6d2e7d(previous, value):
    return value

def _equal_1ccc953a6d2e7d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a5d5612d175442():
    return None

def _copy_a5d5612d175442(value, deep=False):
    return value

def _store_a5d5612d175442(previous, value):
    return value

def _equal_a5d5612d175442(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3f939470e743e9():
    return None

def _copy_3f939470e743e9(value, deep=False):
    return value

def _store_3f939470e743e9(previous, value):
    return value

def _equal_3f939470e743e9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b1fb0c471b3455():
    return None

def _copy_b1fb0c471b3455(value, deep=False):
    return value

def _store_b1fb0c471b3455(previous, value):
    return value

def _equal_b1fb0c471b3455(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_dde3df8c26a680():
    return None

def _copy_dde3df8c26a680(value, deep=False):
    return value

def _store_dde3df8c26a680(previous, value):
    return value

def _equal_dde3df8c26a680(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8f80210e5a7e19():
    return None

def _copy_8f80210e5a7e19(value, deep=False):
    return value

def _store_8f80210e5a7e19(previous, value):
    return value

def _equal_8f80210e5a7e19(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0e52a8964e383c():
    return None

def _copy_0e52a8964e383c(value, deep=False):
    return value

def _store_0e52a8964e383c(previous, value):
    return value

def _equal_0e52a8964e383c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b586b6a02d8cef():
    return None

def _copy_b586b6a02d8cef(value, deep=False):
    return value

def _store_b586b6a02d8cef(previous, value):
    return value

def _equal_b586b6a02d8cef(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0af296472ce24c():
    return None

def _copy_0af296472ce24c(value, deep=False):
    return value

def _store_0af296472ce24c(previous, value):
    return value

def _equal_0af296472ce24c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c7abda3fd871bf():
    return None

def _copy_c7abda3fd871bf(value, deep=False):
    return value

def _store_c7abda3fd871bf(previous, value):
    return value

def _equal_c7abda3fd871bf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_01d625b4853fd3():
    return None

def _copy_01d625b4853fd3(value, deep=False):
    return value

def _store_01d625b4853fd3(previous, value):
    return value

def _equal_01d625b4853fd3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d203849d7c71a2():
    return None

def _copy_d203849d7c71a2(value, deep=False):
    return value

def _store_d203849d7c71a2(previous, value):
    return value

def _equal_d203849d7c71a2(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d61e5d11d245ae():
    return None

def _copy_d61e5d11d245ae(value, deep=False):
    return value

def _store_d61e5d11d245ae(previous, value):
    return value

def _equal_d61e5d11d245ae(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d640d2fd986654():
    return None

def _copy_d640d2fd986654(value, deep=False):
    return value

def _store_d640d2fd986654(previous, value):
    return value

def _equal_d640d2fd986654(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_47a1f745fe2001():
    return None

def _copy_47a1f745fe2001(value, deep=False):
    return value

def _store_47a1f745fe2001(previous, value):
    return value

def _equal_47a1f745fe2001(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e90a9fe5ca2f8a():
    return None

def _copy_e90a9fe5ca2f8a(value, deep=False):
    return value

def _store_e90a9fe5ca2f8a(previous, value):
    return value

def _equal_e90a9fe5ca2f8a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e5d932870930c8():
    return None

def _copy_e5d932870930c8(value, deep=False):
    return value

def _store_e5d932870930c8(previous, value):
    return value

def _equal_e5d932870930c8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1209208628ea17():
    return None

def _copy_1209208628ea17(value, deep=False):
    return value

def _store_1209208628ea17(previous, value):
    return value

def _equal_1209208628ea17(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_22e4700a1cb0ed():
    return None

def _copy_22e4700a1cb0ed(value, deep=False):
    return value

def _store_22e4700a1cb0ed(previous, value):
    return value

def _equal_22e4700a1cb0ed(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8dc6438624f5a9():
    return None

def _copy_8dc6438624f5a9(value, deep=False):
    return value

def _store_8dc6438624f5a9(previous, value):
    return value

def _equal_8dc6438624f5a9(left, right):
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

def _zero_4522b1b808837b():
    return None

def _copy_4522b1b808837b(value, deep=False):
    return value

def _store_4522b1b808837b(previous, value):
    return value

def _equal_4522b1b808837b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b190aeb9fbc9e5():
    return None

def _copy_b190aeb9fbc9e5(value, deep=False):
    return value

def _store_b190aeb9fbc9e5(previous, value):
    return value

def _equal_b190aeb9fbc9e5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c2503d5d91db96():
    return None

def _copy_c2503d5d91db96(value, deep=False):
    return value

def _store_c2503d5d91db96(previous, value):
    return value

def _equal_c2503d5d91db96(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2256a303868aa3():
    return None

def _copy_2256a303868aa3(value, deep=False):
    return value

def _store_2256a303868aa3(previous, value):
    return value

def _equal_2256a303868aa3(left, right):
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

def _zero_22d20f53c29d04():
    return None

def _copy_22d20f53c29d04(value, deep=False):
    return value

def _store_22d20f53c29d04(previous, value):
    return value

def _equal_22d20f53c29d04(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b59292a39d8b23():
    return None

def _copy_b59292a39d8b23(value, deep=False):
    return value

def _store_b59292a39d8b23(previous, value):
    return value

def _equal_b59292a39d8b23(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_562f855973070a():
    return None

def _copy_562f855973070a(value, deep=False):
    return value

def _store_562f855973070a(previous, value):
    return value

def _equal_562f855973070a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_be596f1864d39b():
    return None

def _copy_be596f1864d39b(value, deep=False):
    return value

def _store_be596f1864d39b(previous, value):
    return value

def _equal_be596f1864d39b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f5c9c479414b20():
    return None

def _copy_f5c9c479414b20(value, deep=False):
    return value

def _store_f5c9c479414b20(previous, value):
    return value

def _equal_f5c9c479414b20(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f2f00db82a41ab():
    return None

def _copy_f2f00db82a41ab(value, deep=False):
    return value

def _store_f2f00db82a41ab(previous, value):
    return value

def _equal_f2f00db82a41ab(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f60cf286594b1b():
    return None

def _copy_f60cf286594b1b(value, deep=False):
    return value

def _store_f60cf286594b1b(previous, value):
    return value

def _equal_f60cf286594b1b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_973794916a8315():
    return None

def _copy_973794916a8315(value, deep=False):
    return value

def _store_973794916a8315(previous, value):
    return value

def _equal_973794916a8315(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_73f6e78aeb9811():
    return None

def _copy_73f6e78aeb9811(value, deep=False):
    return value

def _store_73f6e78aeb9811(previous, value):
    return value

def _equal_73f6e78aeb9811(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_158d49c21263b1():
    return None

def _copy_158d49c21263b1(value, deep=False):
    return value

def _store_158d49c21263b1(previous, value):
    return value

def _equal_158d49c21263b1(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c80e8157e76156():
    return None

def _copy_c80e8157e76156(value, deep=False):
    return value

def _store_c80e8157e76156(previous, value):
    return value

def _equal_c80e8157e76156(left, right):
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

def _zero_2c25f97dc54813():
    return None

def _copy_2c25f97dc54813(value, deep=False):
    return value

def _store_2c25f97dc54813(previous, value):
    return value

def _equal_2c25f97dc54813(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5cc40773ccb67e():
    return None

def _copy_5cc40773ccb67e(value, deep=False):
    return value

def _store_5cc40773ccb67e(previous, value):
    return value

def _equal_5cc40773ccb67e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7a03bdabdabf55():
    return None

def _copy_7a03bdabdabf55(value, deep=False):
    return value

def _store_7a03bdabdabf55(previous, value):
    return value

def _equal_7a03bdabdabf55(left, right):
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

def _zero_333798e33960dd():
    return _Vector([], 0)

def _copy_333798e33960dd(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_74df16a05126fa(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_333798e33960dd(previous, value):
    return value

def _equal_333798e33960dd(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_74df16a05126fa(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_f2c51c12bda7fa():
    return _Vector([], 0)

def _copy_f2c51c12bda7fa(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_37f69ecb266d05(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_f2c51c12bda7fa(previous, value):
    return value

def _equal_f2c51c12bda7fa(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_37f69ecb266d05(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_6e3de86cc0e08d():
    return _Vector([], 0)

def _copy_6e3de86cc0e08d(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_8edacc524fdf4c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_6e3de86cc0e08d(previous, value):
    return value

def _equal_6e3de86cc0e08d(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_8edacc524fdf4c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_12143744f1e01b():
    return _Vector([], 0)

def _copy_12143744f1e01b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_ac3b5d2b54f94f(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_12143744f1e01b(previous, value):
    return value

def _equal_12143744f1e01b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_ac3b5d2b54f94f(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_0ac2e4fc26562b():
    return _Vector([], 0)

def _copy_0ac2e4fc26562b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_3a10d93934c13d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_0ac2e4fc26562b(previous, value):
    return value

def _equal_0ac2e4fc26562b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_3a10d93934c13d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_0cc093e1a62957():
    return _Vector([], 0)

def _copy_0cc093e1a62957(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_3f939470e743e9(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_0cc093e1a62957(previous, value):
    return value

def _equal_0cc093e1a62957(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_3f939470e743e9(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_9f6371bc3d44bd():
    return _Vector([], 0)

def _copy_9f6371bc3d44bd(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_dde3df8c26a680(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_9f6371bc3d44bd(previous, value):
    return value

def _equal_9f6371bc3d44bd(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_dde3df8c26a680(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8f8dcd0e6f3c19():
    return _Vector([], 0)

def _copy_8f8dcd0e6f3c19(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_d61e5d11d245ae(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8f8dcd0e6f3c19(previous, value):
    return value

def _equal_8f8dcd0e6f3c19(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_d61e5d11d245ae(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_df85dedf6be047():
    return _Vector([], 0)

def _copy_df85dedf6be047(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_22e4700a1cb0ed(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_df85dedf6be047(previous, value):
    return value

def _equal_df85dedf6be047(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_22e4700a1cb0ed(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_610d70547ad8a4():
    return _Vector([], 0)

def _copy_610d70547ad8a4(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_b190aeb9fbc9e5(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_610d70547ad8a4(previous, value):
    return value

def _equal_610d70547ad8a4(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_b190aeb9fbc9e5(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_62519efcfc1f85():
    return _Vector([], 0)

def _copy_62519efcfc1f85(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c2503d5d91db96(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_62519efcfc1f85(previous, value):
    return value

def _equal_62519efcfc1f85(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c2503d5d91db96(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8afb878ad6d894():
    return _Vector([], 0)

def _copy_8afb878ad6d894(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_2256a303868aa3(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8afb878ad6d894(previous, value):
    return value

def _equal_8afb878ad6d894(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_2256a303868aa3(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_f85050f5c6145f():
    return None

def _copy_f85050f5c6145f(value, deep=False):
    return value

def _store_f85050f5c6145f(previous, value):
    return value

def _equal_f85050f5c6145f(left, right):
    return left == right

def _zero_6fe78ffee1b598():
    return None

def _copy_6fe78ffee1b598(value, deep=False):
    return value

def _store_6fe78ffee1b598(previous, value):
    return value

def _equal_6fe78ffee1b598(left, right):
    return left == right
