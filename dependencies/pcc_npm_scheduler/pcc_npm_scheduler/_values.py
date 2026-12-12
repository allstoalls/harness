from pcc_npm_scheduler._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
from pcc_npm_scheduler.units.cjs import scheduler_production_min_34323e0960 as unit_d7d74690eefc
from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002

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

def _zero_278cd1c7d9760e():
    return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_56f95c8349._empty_0

def _copy_278cd1c7d9760e(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_56f95c8349(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_56f95c8349(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_278cd1c7d9760e(value, operands):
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

def _store_278cd1c7d9760e(previous, value):
    if not isinstance(previous, unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_56f95c8349) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_278cd1c7d9760e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3a5a10e9472e7f():
    return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_40c4818af0._empty_0

def _copy_3a5a10e9472e7f(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_40c4818af0(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_40c4818af0(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3a5a10e9472e7f(value, operands):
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

def _store_3a5a10e9472e7f(previous, value):
    if not isinstance(previous, unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_40c4818af0) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3a5a10e9472e7f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d89fce310a918d():
    return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_2f59e381b8._empty_0

def _copy_d89fce310a918d(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_2f59e381b8(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_2f59e381b8(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d89fce310a918d(value, operands):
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

def _store_d89fce310a918d(previous, value):
    if not isinstance(previous, unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_2f59e381b8) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d89fce310a918d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_616eea1ea03d48():
    return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_f6b9677502._empty_0

def _copy_616eea1ea03d48(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_f6b9677502(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_f6b9677502(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_616eea1ea03d48(value, operands):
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

def _store_616eea1ea03d48(previous, value):
    if not isinstance(previous, unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_f6b9677502) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_616eea1ea03d48(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_60e5e915e6150a():
    return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_fa13cfb7ea._empty_0

def _copy_60e5e915e6150a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_fa13cfb7ea(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_fa13cfb7ea(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_60e5e915e6150a(value, operands):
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

def _store_60e5e915e6150a(previous, value):
    if not isinstance(previous, unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_fa13cfb7ea) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_60e5e915e6150a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_07f5eee90963eb():
    return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_24bf7565b5._empty_0

def _copy_07f5eee90963eb(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_24bf7565b5(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_24bf7565b5(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_07f5eee90963eb(value, operands):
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

def _store_07f5eee90963eb(previous, value):
    if not isinstance(previous, unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_24bf7565b5) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_07f5eee90963eb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fb4395fa2af775():
    return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_f3768001f6._empty_0

def _copy_fb4395fa2af775(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_f3768001f6(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_f3768001f6(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fb4395fa2af775(value, operands):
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

def _store_fb4395fa2af775(previous, value):
    if not isinstance(previous, unit_d7d74690eefc.Type____tagcompiler_target_npm_catalog_eviden_f3768001f6) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_fb4395fa2af775(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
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

def _zero_210dda400c01f6():
    return None

def _copy_210dda400c01f6(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_210dda400c01f6(previous, value):
    return value

def _equal_210dda400c01f6(left, right):
    return left == right

def _zero_800ebb11f90497():
    return None

def _copy_800ebb11f90497(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_800ebb11f90497(previous, value):
    return value

def _equal_800ebb11f90497(left, right):
    return left == right

def _zero_78fe137819865d():
    return 0

def _copy_78fe137819865d(value, deep=False):
    return value

def _store_78fe137819865d(previous, value):
    return value

def _equal_78fe137819865d(left, right):
    return left == right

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

def _zero_a88e3695f0580c():
    return unit_fd4c3d38e002.Type_t2p_rt_commonjs_ts_JsCommonJsFrame_825___36648fe477(_zero_37f69ecb266d05(), _zero_1ccc953a6d2e7d(), _zero_1ccc953a6d2e7d(), _zero_1ccc953a6d2e7d(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05())

def _copy_a88e3695f0580c(value, deep=False):
    return unit_fd4c3d38e002.Type_t2p_rt_commonjs_ts_JsCommonJsFrame_825___36648fe477(_copy_37f69ecb266d05(value._read(0), deep), _copy_1ccc953a6d2e7d(value._read(1), deep), _copy_1ccc953a6d2e7d(value._read(2), deep), _copy_1ccc953a6d2e7d(value._read(3), deep), _copy_37f69ecb266d05(value._read(4), deep), _copy_37f69ecb266d05(value._read(5), deep))

def _store_a88e3695f0580c(previous, value):
    if not isinstance(previous, unit_fd4c3d38e002.Type_t2p_rt_commonjs_ts_JsCommonJsFrame_825___36648fe477):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_37f69ecb266d05(previous._peek(4), field4))
    previous._write(5, _store_37f69ecb266d05(previous._peek(5), field5))
    return previous

def _equal_a88e3695f0580c(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_1ccc953a6d2e7d(left._read(1), right._read(1)) and _equal_1ccc953a6d2e7d(left._read(2), right._read(2)) and _equal_1ccc953a6d2e7d(left._read(3), right._read(3)) and _equal_37f69ecb266d05(left._read(4), right._read(4)) and _equal_37f69ecb266d05(left._read(5), right._read(5))

def _zero_a7fa9654094ce3():
    return unit_fd4c3d38e002.Type_t2p_rt_commonjs_ts_JsCommonJsModule_1151_c5ebd96a25(_zero_210dda400c01f6(), _zero_800ebb11f90497(), _zero_cdbac483e983d0(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_a7fa9654094ce3(value, deep=False):
    return unit_fd4c3d38e002.Type_t2p_rt_commonjs_ts_JsCommonJsModule_1151_c5ebd96a25(_copy_210dda400c01f6(value._read(0), deep), _copy_800ebb11f90497(value._read(1), deep), _copy_cdbac483e983d0(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_a7fa9654094ce3(previous, value):
    if not isinstance(previous, unit_fd4c3d38e002.Type_t2p_rt_commonjs_ts_JsCommonJsModule_1151_c5ebd96a25):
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

def _equal_a7fa9654094ce3(left, right):
    return _equal_210dda400c01f6(left._read(0), right._read(0)) and _equal_800ebb11f90497(left._read(1), right._read(1)) and _equal_cdbac483e983d0(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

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

def _zero_1ccc953a6d2e7d():
    return None

def _copy_1ccc953a6d2e7d(value, deep=False):
    return value

def _store_1ccc953a6d2e7d(previous, value):
    return value

def _equal_1ccc953a6d2e7d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3e7210bed7f1a1():
    return None

def _copy_3e7210bed7f1a1(value, deep=False):
    return value

def _store_3e7210bed7f1a1(previous, value):
    return value

def _equal_3e7210bed7f1a1(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a6c21904526768():
    return None

def _copy_a6c21904526768(value, deep=False):
    return value

def _store_a6c21904526768(previous, value):
    return value

def _equal_a6c21904526768(left, right):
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

def _zero_b59292a39d8b23():
    return None

def _copy_b59292a39d8b23(value, deep=False):
    return value

def _store_b59292a39d8b23(previous, value):
    return value

def _equal_b59292a39d8b23(left, right):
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

def _zero_42fd82b6fabb5b():
    return None

def _copy_42fd82b6fabb5b(value, deep=False):
    return value

def _store_42fd82b6fabb5b(previous, value):
    return value

def _equal_42fd82b6fabb5b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_cdbac483e983d0():
    return None

def _copy_cdbac483e983d0(value, deep=False):
    return value

def _store_cdbac483e983d0(previous, value):
    return value

def _equal_cdbac483e983d0(left, right):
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

def _zero_04952543c8068d():
    return _Vector([], 0)

def _copy_04952543c8068d(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1ccc953a6d2e7d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_04952543c8068d(previous, value):
    return value

def _equal_04952543c8068d(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1ccc953a6d2e7d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_14e2394a163690():
    return _Vector([], 0)

def _copy_14e2394a163690(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_3e7210bed7f1a1(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_14e2394a163690(previous, value):
    return value

def _equal_14e2394a163690(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_3e7210bed7f1a1(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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
