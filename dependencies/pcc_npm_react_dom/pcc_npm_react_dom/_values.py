from pcc_npm_react_dom._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5 import types as unit_8b4e7dbbc4ec
from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
from pcc_npm_react_dom.units.cjs.react_dom_client_production_827595aaad import types as unit_ad1326b8da31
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

def _zero_266e2cb81b6476():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_682288d5ae._empty_0

def _copy_266e2cb81b6476(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_682288d5ae(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_682288d5ae(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_266e2cb81b6476(value, operands):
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

def _store_266e2cb81b6476(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_682288d5ae) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_266e2cb81b6476(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_84247beacb7974():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_52efd698b1._empty_0

def _copy_84247beacb7974(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_52efd698b1(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_52efd698b1(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_84247beacb7974(value, operands):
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

def _store_84247beacb7974(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_52efd698b1) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_84247beacb7974(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_145a22356f525f():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1b3f55eb4f._empty_0

def _copy_145a22356f525f(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1b3f55eb4f(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1b3f55eb4f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_145a22356f525f(value, operands):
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

def _store_145a22356f525f(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1b3f55eb4f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_145a22356f525f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_92f4bb650b6c33():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_badd83a942._empty_0

def _copy_92f4bb650b6c33(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_badd83a942(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_badd83a942(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_92f4bb650b6c33(value, operands):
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

def _store_92f4bb650b6c33(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_badd83a942) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_92f4bb650b6c33(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_43569c521fb95c():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a082952c46._empty_0

def _copy_43569c521fb95c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a082952c46(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a082952c46(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_43569c521fb95c(value, operands):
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

def _store_43569c521fb95c(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a082952c46) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_43569c521fb95c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_258e4ca76f398e():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_df6ca6f9c1._empty_0

def _copy_258e4ca76f398e(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_df6ca6f9c1(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_df6ca6f9c1(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_258e4ca76f398e(value, operands):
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

def _store_258e4ca76f398e(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_df6ca6f9c1) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_258e4ca76f398e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_69cfe334584120():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3b3cf0ddba._empty_0

def _copy_69cfe334584120(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3b3cf0ddba(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3b3cf0ddba(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_69cfe334584120(value, operands):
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

def _store_69cfe334584120(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3b3cf0ddba) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_69cfe334584120(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5969a518cf1a72():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6770ef5fbf._empty_0

def _copy_5969a518cf1a72(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6770ef5fbf(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6770ef5fbf(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5969a518cf1a72(value, operands):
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

def _store_5969a518cf1a72(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6770ef5fbf) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_5969a518cf1a72(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_960f4d24b8ef02():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_9854bda89e._empty_0

def _copy_960f4d24b8ef02(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_9854bda89e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_9854bda89e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_960f4d24b8ef02(value, operands):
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

def _store_960f4d24b8ef02(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_9854bda89e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_960f4d24b8ef02(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_37f49a334d535b():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_19d511a52a._empty_0

def _copy_37f49a334d535b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_19d511a52a(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_19d511a52a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_37f49a334d535b(value, operands):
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

def _store_37f49a334d535b(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_19d511a52a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_37f49a334d535b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9ecf7443f10e94():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6f5df9bde8._empty_0

def _copy_9ecf7443f10e94(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6f5df9bde8(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6f5df9bde8(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9ecf7443f10e94(value, operands):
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

def _store_9ecf7443f10e94(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6f5df9bde8) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_9ecf7443f10e94(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f7dccd321cec4a():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b41bf45523._empty_0

def _copy_f7dccd321cec4a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b41bf45523(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b41bf45523(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f7dccd321cec4a(value, operands):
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

def _store_f7dccd321cec4a(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b41bf45523) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f7dccd321cec4a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_397e04dca8a60f():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1945109cbb._empty_0

def _copy_397e04dca8a60f(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1945109cbb(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1945109cbb(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_397e04dca8a60f(value, operands):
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

def _store_397e04dca8a60f(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1945109cbb) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_397e04dca8a60f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_da6d4eadf81d77():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8fcf9bd52d._empty_0

def _copy_da6d4eadf81d77(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8fcf9bd52d(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8fcf9bd52d(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_da6d4eadf81d77(value, operands):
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

def _store_da6d4eadf81d77(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8fcf9bd52d) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_da6d4eadf81d77(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1f34da2e677a47():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7dfe27faa9._empty_0

def _copy_1f34da2e677a47(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7dfe27faa9(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7dfe27faa9(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1f34da2e677a47(value, operands):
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

def _store_1f34da2e677a47(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7dfe27faa9) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_1f34da2e677a47(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5bc2960160c6d2():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ea69aae9a1._empty_0

def _copy_5bc2960160c6d2(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ea69aae9a1(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ea69aae9a1(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5bc2960160c6d2(value, operands):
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

def _store_5bc2960160c6d2(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ea69aae9a1) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_5bc2960160c6d2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_617aeddd6f52c3():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8a120a3ed0._empty_0

def _copy_617aeddd6f52c3(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8a120a3ed0(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8a120a3ed0(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_617aeddd6f52c3(value, operands):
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

def _store_617aeddd6f52c3(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8a120a3ed0) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_617aeddd6f52c3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5a6883804419ec():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ca27c1d1a8._empty_0

def _copy_5a6883804419ec(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ca27c1d1a8(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ca27c1d1a8(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5a6883804419ec(value, operands):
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

def _store_5a6883804419ec(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ca27c1d1a8) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_5a6883804419ec(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_60af7097128344():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_916a5a9e70._empty_0

def _copy_60af7097128344(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_916a5a9e70(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_916a5a9e70(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_60af7097128344(value, operands):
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

def _store_60af7097128344(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_916a5a9e70) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_60af7097128344(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_86fcefb7cc7676():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e2fd5c9d08._empty_0

def _copy_86fcefb7cc7676(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e2fd5c9d08(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e2fd5c9d08(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_86fcefb7cc7676(value, operands):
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

def _store_86fcefb7cc7676(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e2fd5c9d08) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_86fcefb7cc7676(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_68f3453a72adf2():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7ce12a98a7._empty_0

def _copy_68f3453a72adf2(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7ce12a98a7(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7ce12a98a7(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_68f3453a72adf2(value, operands):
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

def _store_68f3453a72adf2(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7ce12a98a7) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_68f3453a72adf2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6e3b2354cc6700():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c234e0ae78._empty_0

def _copy_6e3b2354cc6700(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c234e0ae78(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c234e0ae78(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6e3b2354cc6700(value, operands):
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

def _store_6e3b2354cc6700(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c234e0ae78) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6e3b2354cc6700(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dca911e44aa4a7():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c067652d44._empty_0

def _copy_dca911e44aa4a7(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c067652d44(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c067652d44(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dca911e44aa4a7(value, operands):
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

def _store_dca911e44aa4a7(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c067652d44) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_dca911e44aa4a7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e6e13d1490d4b5():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_40ca5dc7c1._empty_0

def _copy_e6e13d1490d4b5(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_40ca5dc7c1(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_40ca5dc7c1(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e6e13d1490d4b5(value, operands):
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

def _store_e6e13d1490d4b5(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_40ca5dc7c1) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e6e13d1490d4b5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f2ee304c662eec():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5012ab7c89._empty_0

def _copy_f2ee304c662eec(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5012ab7c89(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5012ab7c89(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f2ee304c662eec(value, operands):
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

def _store_f2ee304c662eec(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5012ab7c89) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f2ee304c662eec(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0fe9ab75e87a57():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dd907b0cfb._empty_0

def _copy_0fe9ab75e87a57(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dd907b0cfb(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dd907b0cfb(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0fe9ab75e87a57(value, operands):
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

def _store_0fe9ab75e87a57(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dd907b0cfb) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0fe9ab75e87a57(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ad72c1ff8af620():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_9a4a690708._empty_0

def _copy_ad72c1ff8af620(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_9a4a690708(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_9a4a690708(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ad72c1ff8af620(value, operands):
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

def _store_ad72c1ff8af620(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_9a4a690708) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ad72c1ff8af620(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f046dd981d17d7():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ecc6cb3d74._empty_0

def _copy_f046dd981d17d7(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ecc6cb3d74(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ecc6cb3d74(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f046dd981d17d7(value, operands):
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

def _store_f046dd981d17d7(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ecc6cb3d74) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f046dd981d17d7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_35689ba55f8ab6():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8b2e5e52fc._empty_0

def _copy_35689ba55f8ab6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8b2e5e52fc(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8b2e5e52fc(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_35689ba55f8ab6(value, operands):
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

def _store_35689ba55f8ab6(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8b2e5e52fc) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_35689ba55f8ab6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_231ea536af4330():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e6703f6986._empty_0

def _copy_231ea536af4330(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e6703f6986(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e6703f6986(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_231ea536af4330(value, operands):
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

def _store_231ea536af4330(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e6703f6986) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_231ea536af4330(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_55d580daf0e6aa():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_480738f480._empty_0

def _copy_55d580daf0e6aa(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_480738f480(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_480738f480(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_55d580daf0e6aa(value, operands):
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

def _store_55d580daf0e6aa(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_480738f480) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_55d580daf0e6aa(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3795187860919f():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4caa360ed._empty_0

def _copy_3795187860919f(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4caa360ed(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4caa360ed(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3795187860919f(value, operands):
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

def _store_3795187860919f(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4caa360ed) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3795187860919f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0546ee5d3e5a5d():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5ffbd5a531._empty_0

def _copy_0546ee5d3e5a5d(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5ffbd5a531(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5ffbd5a531(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0546ee5d3e5a5d(value, operands):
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

def _store_0546ee5d3e5a5d(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5ffbd5a531) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0546ee5d3e5a5d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ae9ce499786851():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f295070f38._empty_0

def _copy_ae9ce499786851(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f295070f38(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f295070f38(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ae9ce499786851(value, operands):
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

def _store_ae9ce499786851(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f295070f38) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ae9ce499786851(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c886da5e1cf116():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_037555d60f._empty_0

def _copy_c886da5e1cf116(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_037555d60f(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_037555d60f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c886da5e1cf116(value, operands):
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

def _store_c886da5e1cf116(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_037555d60f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c886da5e1cf116(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6d435b84ad9335():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e0f7315ffc._empty_0

def _copy_6d435b84ad9335(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e0f7315ffc(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e0f7315ffc(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6d435b84ad9335(value, operands):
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

def _store_6d435b84ad9335(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e0f7315ffc) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6d435b84ad9335(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2f7d4ac4c40992():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8aceade663._empty_0

def _copy_2f7d4ac4c40992(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8aceade663(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8aceade663(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2f7d4ac4c40992(value, operands):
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

def _store_2f7d4ac4c40992(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8aceade663) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_2f7d4ac4c40992(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d5bf5a068a4d08():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6bcc6901f7._empty_0

def _copy_d5bf5a068a4d08(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6bcc6901f7(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6bcc6901f7(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d5bf5a068a4d08(value, operands):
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

def _store_d5bf5a068a4d08(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_6bcc6901f7) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d5bf5a068a4d08(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c17e84fd45515a():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8b8c3fee29._empty_0

def _copy_c17e84fd45515a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8b8c3fee29(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8b8c3fee29(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c17e84fd45515a(value, operands):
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

def _store_c17e84fd45515a(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8b8c3fee29) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c17e84fd45515a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6a3c4b8d1934ce():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a2fb0a036c._empty_0

def _copy_6a3c4b8d1934ce(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a2fb0a036c(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a2fb0a036c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6a3c4b8d1934ce(value, operands):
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

def _store_6a3c4b8d1934ce(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a2fb0a036c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6a3c4b8d1934ce(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e4b827b2b437e9():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_21b20a9406._empty_0

def _copy_e4b827b2b437e9(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_21b20a9406(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_21b20a9406(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e4b827b2b437e9(value, operands):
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

def _store_e4b827b2b437e9(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_21b20a9406) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e4b827b2b437e9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c5cba0fd6acfa0():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dbf3ca1d70._empty_0

def _copy_c5cba0fd6acfa0(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dbf3ca1d70(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dbf3ca1d70(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c5cba0fd6acfa0(value, operands):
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

def _store_c5cba0fd6acfa0(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dbf3ca1d70) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c5cba0fd6acfa0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3092863298f1fb():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3ecfba43ed._empty_0

def _copy_3092863298f1fb(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3ecfba43ed(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3ecfba43ed(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3092863298f1fb(value, operands):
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

def _store_3092863298f1fb(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3ecfba43ed) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3092863298f1fb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_50ac7c4ec7edb9():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_86fa3fc6f3._empty_0

def _copy_50ac7c4ec7edb9(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_86fa3fc6f3(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_86fa3fc6f3(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_50ac7c4ec7edb9(value, operands):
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

def _store_50ac7c4ec7edb9(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_86fa3fc6f3) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_50ac7c4ec7edb9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_09e009090a428c():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3f2f176687._empty_0

def _copy_09e009090a428c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3f2f176687(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3f2f176687(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_09e009090a428c(value, operands):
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

def _store_09e009090a428c(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_3f2f176687) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_09e009090a428c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4485897e19712a():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a3bed20f4e._empty_0

def _copy_4485897e19712a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a3bed20f4e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a3bed20f4e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4485897e19712a(value, operands):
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

def _store_4485897e19712a(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a3bed20f4e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_4485897e19712a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_049ac54a8f0462():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_354211da45._empty_0

def _copy_049ac54a8f0462(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_354211da45(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_354211da45(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_049ac54a8f0462(value, operands):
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

def _store_049ac54a8f0462(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_354211da45) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_049ac54a8f0462(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_efb6be44af0221():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_824376fffa._empty_0

def _copy_efb6be44af0221(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_824376fffa(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_824376fffa(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_efb6be44af0221(value, operands):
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

def _store_efb6be44af0221(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_824376fffa) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_efb6be44af0221(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e92be5b5972f0e():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_70b50f1e03._empty_0

def _copy_e92be5b5972f0e(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_70b50f1e03(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_70b50f1e03(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e92be5b5972f0e(value, operands):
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

def _store_e92be5b5972f0e(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_70b50f1e03) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e92be5b5972f0e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e9841af8fcae73():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_986ef6c2a5._empty_0

def _copy_e9841af8fcae73(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_986ef6c2a5(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_986ef6c2a5(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e9841af8fcae73(value, operands):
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

def _store_e9841af8fcae73(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_986ef6c2a5) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e9841af8fcae73(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_67ee34cb9ca6f6():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ba57016e79._empty_0

def _copy_67ee34cb9ca6f6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ba57016e79(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ba57016e79(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_67ee34cb9ca6f6(value, operands):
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

def _store_67ee34cb9ca6f6(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ba57016e79) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_67ee34cb9ca6f6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3a3918f199cbf0():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4e23df548f._empty_0

def _copy_3a3918f199cbf0(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4e23df548f(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4e23df548f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3a3918f199cbf0(value, operands):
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

def _store_3a3918f199cbf0(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4e23df548f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3a3918f199cbf0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d02e790e56f8bc():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0e7f1468e5._empty_0

def _copy_d02e790e56f8bc(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0e7f1468e5(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0e7f1468e5(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d02e790e56f8bc(value, operands):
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

def _store_d02e790e56f8bc(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0e7f1468e5) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d02e790e56f8bc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0fad1337f854b8():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a59c8cf7fb._empty_0

def _copy_0fad1337f854b8(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a59c8cf7fb(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a59c8cf7fb(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0fad1337f854b8(value, operands):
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

def _store_0fad1337f854b8(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a59c8cf7fb) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0fad1337f854b8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7f501be0c79c2f():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b448bb1e02._empty_0

def _copy_7f501be0c79c2f(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b448bb1e02(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b448bb1e02(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7f501be0c79c2f(value, operands):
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

def _store_7f501be0c79c2f(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b448bb1e02) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7f501be0c79c2f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_12029009d7475c():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_32a398eace._empty_0

def _copy_12029009d7475c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_32a398eace(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_32a398eace(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_12029009d7475c(value, operands):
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

def _store_12029009d7475c(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_32a398eace) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_12029009d7475c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d90515ed10d0dd():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_241667e02b._empty_0

def _copy_d90515ed10d0dd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_241667e02b(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_241667e02b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d90515ed10d0dd(value, operands):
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

def _store_d90515ed10d0dd(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_241667e02b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d90515ed10d0dd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9a1332a2e20449():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_50c3085893._empty_0

def _copy_9a1332a2e20449(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_50c3085893(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_50c3085893(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9a1332a2e20449(value, operands):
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

def _store_9a1332a2e20449(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_50c3085893) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_9a1332a2e20449(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_83a3c61873ceee():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b0b4e9c9fa._empty_0

def _copy_83a3c61873ceee(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b0b4e9c9fa(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b0b4e9c9fa(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_83a3c61873ceee(value, operands):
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

def _store_83a3c61873ceee(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b0b4e9c9fa) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_83a3c61873ceee(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_30ad41aa753868():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0f825628ec._empty_0

def _copy_30ad41aa753868(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0f825628ec(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0f825628ec(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_30ad41aa753868(value, operands):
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

def _store_30ad41aa753868(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0f825628ec) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_30ad41aa753868(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d89f5bf840b4ae():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e7140d2e46._empty_0

def _copy_d89f5bf840b4ae(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e7140d2e46(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e7140d2e46(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d89f5bf840b4ae(value, operands):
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

def _store_d89f5bf840b4ae(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e7140d2e46) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d89f5bf840b4ae(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d27224bbe3f242():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5bd051809c._empty_0

def _copy_d27224bbe3f242(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5bd051809c(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5bd051809c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d27224bbe3f242(value, operands):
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

def _store_d27224bbe3f242(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5bd051809c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d27224bbe3f242(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b5dafbb7f550ba():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ba5ba0841e._empty_0

def _copy_b5dafbb7f550ba(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ba5ba0841e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ba5ba0841e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b5dafbb7f550ba(value, operands):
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

def _store_b5dafbb7f550ba(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ba5ba0841e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_b5dafbb7f550ba(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b7609f8b7133a7():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7cac6ff1e4._empty_0

def _copy_b7609f8b7133a7(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7cac6ff1e4(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7cac6ff1e4(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b7609f8b7133a7(value, operands):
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

def _store_b7609f8b7133a7(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7cac6ff1e4) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_b7609f8b7133a7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d60a25202b492a():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_af88679e04._empty_0

def _copy_d60a25202b492a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_af88679e04(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_af88679e04(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d60a25202b492a(value, operands):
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

def _store_d60a25202b492a(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_af88679e04) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d60a25202b492a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_01dc8a0a2e161b():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7bd9c1714d._empty_0

def _copy_01dc8a0a2e161b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7bd9c1714d(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7bd9c1714d(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_01dc8a0a2e161b(value, operands):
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

def _store_01dc8a0a2e161b(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7bd9c1714d) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_01dc8a0a2e161b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_992357ba5f429b():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2cadeb3107._empty_0

def _copy_992357ba5f429b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2cadeb3107(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2cadeb3107(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_992357ba5f429b(value, operands):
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

def _store_992357ba5f429b(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2cadeb3107) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_992357ba5f429b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_551c208f30c19e():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_fff1b82143._empty_0

def _copy_551c208f30c19e(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_fff1b82143(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_fff1b82143(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_551c208f30c19e(value, operands):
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

def _store_551c208f30c19e(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_fff1b82143) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_551c208f30c19e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a8208e32685502():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f89da6e463._empty_0

def _copy_a8208e32685502(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f89da6e463(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f89da6e463(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a8208e32685502(value, operands):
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

def _store_a8208e32685502(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f89da6e463) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a8208e32685502(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_20b389a35d89cf():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b9cb98485c._empty_0

def _copy_20b389a35d89cf(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b9cb98485c(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b9cb98485c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_20b389a35d89cf(value, operands):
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

def _store_20b389a35d89cf(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b9cb98485c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_20b389a35d89cf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ba1330aabad46c():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_63f767b6b4._empty_0

def _copy_ba1330aabad46c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_63f767b6b4(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_63f767b6b4(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ba1330aabad46c(value, operands):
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

def _store_ba1330aabad46c(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_63f767b6b4) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ba1330aabad46c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c079dbea0a7db3():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_20be4df32c._empty_0

def _copy_c079dbea0a7db3(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_20be4df32c(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_20be4df32c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c079dbea0a7db3(value, operands):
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

def _store_c079dbea0a7db3(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_20be4df32c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c079dbea0a7db3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_01cbe856fff877():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_649c177d79._empty_0

def _copy_01cbe856fff877(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_649c177d79(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_649c177d79(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_01cbe856fff877(value, operands):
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

def _store_01cbe856fff877(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_649c177d79) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_01cbe856fff877(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_140d9518b13f44():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_96634dcbc6._empty_0

def _copy_140d9518b13f44(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_96634dcbc6(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_96634dcbc6(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_140d9518b13f44(value, operands):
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

def _store_140d9518b13f44(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_96634dcbc6) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_140d9518b13f44(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c2aeb68e058482():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e702748d3d._empty_0

def _copy_c2aeb68e058482(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e702748d3d(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e702748d3d(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c2aeb68e058482(value, operands):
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

def _store_c2aeb68e058482(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e702748d3d) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c2aeb68e058482(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a34d82c2085b2a():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b807a44457._empty_0

def _copy_a34d82c2085b2a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b807a44457(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b807a44457(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a34d82c2085b2a(value, operands):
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

def _store_a34d82c2085b2a(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b807a44457) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a34d82c2085b2a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2b7db7986f2a03():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c3638f41f7._empty_0

def _copy_2b7db7986f2a03(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c3638f41f7(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c3638f41f7(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2b7db7986f2a03(value, operands):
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

def _store_2b7db7986f2a03(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c3638f41f7) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_2b7db7986f2a03(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_919bcf924806ae():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8eb79709e8._empty_0

def _copy_919bcf924806ae(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8eb79709e8(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8eb79709e8(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_919bcf924806ae(value, operands):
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

def _store_919bcf924806ae(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8eb79709e8) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_919bcf924806ae(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c8464441cf1a48():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_53042408f2._empty_0

def _copy_c8464441cf1a48(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_53042408f2(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_53042408f2(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c8464441cf1a48(value, operands):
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

def _store_c8464441cf1a48(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_53042408f2) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c8464441cf1a48(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e3a8e3ff67dfbd():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2f9a3d5b53._empty_0

def _copy_e3a8e3ff67dfbd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2f9a3d5b53(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2f9a3d5b53(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e3a8e3ff67dfbd(value, operands):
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

def _store_e3a8e3ff67dfbd(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2f9a3d5b53) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e3a8e3ff67dfbd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0052fc9e0de2b6():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_911cd8dfdd._empty_0

def _copy_0052fc9e0de2b6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_911cd8dfdd(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_911cd8dfdd(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0052fc9e0de2b6(value, operands):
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

def _store_0052fc9e0de2b6(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_911cd8dfdd) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0052fc9e0de2b6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d1151b2d0df5f1():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e2f34173df._empty_0

def _copy_d1151b2d0df5f1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e2f34173df(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e2f34173df(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d1151b2d0df5f1(value, operands):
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

def _store_d1151b2d0df5f1(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e2f34173df) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d1151b2d0df5f1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ab5574dda5eea5():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8d6b1cd487._empty_0

def _copy_ab5574dda5eea5(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8d6b1cd487(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8d6b1cd487(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ab5574dda5eea5(value, operands):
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

def _store_ab5574dda5eea5(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8d6b1cd487) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ab5574dda5eea5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4b26c9e5a37a03():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f512f71f36._empty_0

def _copy_4b26c9e5a37a03(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f512f71f36(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f512f71f36(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4b26c9e5a37a03(value, operands):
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

def _store_4b26c9e5a37a03(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f512f71f36) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_4b26c9e5a37a03(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7f221755ee850c():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_41a6bf7ce1._empty_0

def _copy_7f221755ee850c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_41a6bf7ce1(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_41a6bf7ce1(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7f221755ee850c(value, operands):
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

def _store_7f221755ee850c(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_41a6bf7ce1) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7f221755ee850c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_718058f20ea8ff():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4c333eaee._empty_0

def _copy_718058f20ea8ff(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4c333eaee(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4c333eaee(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_718058f20ea8ff(value, operands):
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

def _store_718058f20ea8ff(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4c333eaee) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_718058f20ea8ff(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_be1c12c6814718():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_96fb79e193._empty_0

def _copy_be1c12c6814718(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_96fb79e193(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_96fb79e193(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_be1c12c6814718(value, operands):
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

def _store_be1c12c6814718(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_96fb79e193) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_be1c12c6814718(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f0381d5dc1bb89():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1ec5c6a516._empty_0

def _copy_f0381d5dc1bb89(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1ec5c6a516(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1ec5c6a516(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f0381d5dc1bb89(value, operands):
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

def _store_f0381d5dc1bb89(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1ec5c6a516) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f0381d5dc1bb89(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d45a696795feb1():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f02d053b8e._empty_0

def _copy_d45a696795feb1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f02d053b8e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f02d053b8e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d45a696795feb1(value, operands):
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

def _store_d45a696795feb1(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f02d053b8e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d45a696795feb1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b5ed6a25c50d66():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4c2106a2b0._empty_0

def _copy_b5ed6a25c50d66(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4c2106a2b0(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4c2106a2b0(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b5ed6a25c50d66(value, operands):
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

def _store_b5ed6a25c50d66(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4c2106a2b0) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_b5ed6a25c50d66(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c8914a966702fc():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8f5c39385b._empty_0

def _copy_c8914a966702fc(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8f5c39385b(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8f5c39385b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c8914a966702fc(value, operands):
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

def _store_c8914a966702fc(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8f5c39385b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c8914a966702fc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_df06a84a84d8a1():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_02c561fe74._empty_0

def _copy_df06a84a84d8a1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_02c561fe74(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_02c561fe74(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_df06a84a84d8a1(value, operands):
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

def _store_df06a84a84d8a1(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_02c561fe74) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_df06a84a84d8a1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_53d8b7848926d6():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_56828329f2._empty_0

def _copy_53d8b7848926d6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_56828329f2(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_56828329f2(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_53d8b7848926d6(value, operands):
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

def _store_53d8b7848926d6(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_56828329f2) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_53d8b7848926d6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7125f3c642b40d():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1d2c8800cf._empty_0

def _copy_7125f3c642b40d(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1d2c8800cf(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1d2c8800cf(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7125f3c642b40d(value, operands):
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

def _store_7125f3c642b40d(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1d2c8800cf) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7125f3c642b40d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9390cf336f00a9():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1ecf2de39b._empty_0

def _copy_9390cf336f00a9(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1ecf2de39b(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1ecf2de39b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9390cf336f00a9(value, operands):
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

def _store_9390cf336f00a9(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1ecf2de39b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_9390cf336f00a9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a8cb39d7a289ab():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c1d5ea1448._empty_0

def _copy_a8cb39d7a289ab(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c1d5ea1448(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c1d5ea1448(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a8cb39d7a289ab(value, operands):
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

def _store_a8cb39d7a289ab(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c1d5ea1448) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a8cb39d7a289ab(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_05d804b9fda241():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_02091a70a2._empty_0

def _copy_05d804b9fda241(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_02091a70a2(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_02091a70a2(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_05d804b9fda241(value, operands):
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

def _store_05d804b9fda241(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_02091a70a2) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_05d804b9fda241(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6d01b94524e5f6():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2268f79645._empty_0

def _copy_6d01b94524e5f6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2268f79645(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2268f79645(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6d01b94524e5f6(value, operands):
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

def _store_6d01b94524e5f6(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2268f79645) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6d01b94524e5f6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_208ec856e2962c():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dfd1c37b79._empty_0

def _copy_208ec856e2962c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dfd1c37b79(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dfd1c37b79(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_208ec856e2962c(value, operands):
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

def _store_208ec856e2962c(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dfd1c37b79) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_208ec856e2962c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ef876191279ef0():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_39630f7809._empty_0

def _copy_ef876191279ef0(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_39630f7809(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_39630f7809(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ef876191279ef0(value, operands):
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

def _store_ef876191279ef0(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_39630f7809) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ef876191279ef0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6ecf1dfe7bcb68():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c4000b582d._empty_0

def _copy_6ecf1dfe7bcb68(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c4000b582d(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c4000b582d(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6ecf1dfe7bcb68(value, operands):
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

def _store_6ecf1dfe7bcb68(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c4000b582d) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6ecf1dfe7bcb68(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_22de83fa17f5d1():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_99c6960d52._empty_0

def _copy_22de83fa17f5d1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_99c6960d52(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_99c6960d52(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_22de83fa17f5d1(value, operands):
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

def _store_22de83fa17f5d1(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_99c6960d52) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_22de83fa17f5d1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6e86e33e00f9c1():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c188b8e22c._empty_0

def _copy_6e86e33e00f9c1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c188b8e22c(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c188b8e22c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6e86e33e00f9c1(value, operands):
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

def _store_6e86e33e00f9c1(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c188b8e22c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6e86e33e00f9c1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6b49cff396bf1a():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_993a27f1bc._empty_0

def _copy_6b49cff396bf1a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_993a27f1bc(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_993a27f1bc(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6b49cff396bf1a(value, operands):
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

def _store_6b49cff396bf1a(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_993a27f1bc) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6b49cff396bf1a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3b950338ffa72c():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0798259b1e._empty_0

def _copy_3b950338ffa72c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0798259b1e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0798259b1e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3b950338ffa72c(value, operands):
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

def _store_3b950338ffa72c(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_0798259b1e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3b950338ffa72c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_25e3090ea98915():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_affb8a1be2._empty_0

def _copy_25e3090ea98915(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_affb8a1be2(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_affb8a1be2(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_25e3090ea98915(value, operands):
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

def _store_25e3090ea98915(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_affb8a1be2) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_25e3090ea98915(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d5eb7bbad0a768():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_12d0f621fa._empty_0

def _copy_d5eb7bbad0a768(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_12d0f621fa(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_12d0f621fa(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d5eb7bbad0a768(value, operands):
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

def _store_d5eb7bbad0a768(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_12d0f621fa) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d5eb7bbad0a768(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5a2ec23838f4ef():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5a3db7108c._empty_0

def _copy_5a2ec23838f4ef(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5a3db7108c(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5a3db7108c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5a2ec23838f4ef(value, operands):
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

def _store_5a2ec23838f4ef(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5a3db7108c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_5a2ec23838f4ef(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8a091b20335300():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_bc54e0d260._empty_0

def _copy_8a091b20335300(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_bc54e0d260(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_bc54e0d260(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8a091b20335300(value, operands):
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

def _store_8a091b20335300(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_bc54e0d260) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8a091b20335300(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_db21e75f638cc6():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_df41c03574._empty_0

def _copy_db21e75f638cc6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_df41c03574(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_df41c03574(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_db21e75f638cc6(value, operands):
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

def _store_db21e75f638cc6(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_df41c03574) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_db21e75f638cc6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f0307fc18edcc6():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4f5afeba49._empty_0

def _copy_f0307fc18edcc6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4f5afeba49(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4f5afeba49(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f0307fc18edcc6(value, operands):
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

def _store_f0307fc18edcc6(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4f5afeba49) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f0307fc18edcc6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_74c295988afde2():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b149bf425d._empty_0

def _copy_74c295988afde2(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b149bf425d(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b149bf425d(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_74c295988afde2(value, operands):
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

def _store_74c295988afde2(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b149bf425d) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_74c295988afde2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0d7a4c6542fc09():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e13a910668._empty_0

def _copy_0d7a4c6542fc09(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e13a910668(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e13a910668(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0d7a4c6542fc09(value, operands):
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

def _store_0d7a4c6542fc09(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e13a910668) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0d7a4c6542fc09(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_30423ee50de82b():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7ae98dd941._empty_0

def _copy_30423ee50de82b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7ae98dd941(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7ae98dd941(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_30423ee50de82b(value, operands):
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

def _store_30423ee50de82b(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7ae98dd941) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_30423ee50de82b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_765bd682fcf350():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_90cbf21427._empty_0

def _copy_765bd682fcf350(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_90cbf21427(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_90cbf21427(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_765bd682fcf350(value, operands):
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

def _store_765bd682fcf350(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_90cbf21427) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_765bd682fcf350(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8e1ef0ba511a19():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e530e09dc9._empty_0

def _copy_8e1ef0ba511a19(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e530e09dc9(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e530e09dc9(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8e1ef0ba511a19(value, operands):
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

def _store_8e1ef0ba511a19(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e530e09dc9) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8e1ef0ba511a19(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_62d809d146f03c():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f29ad9ae8f._empty_0

def _copy_62d809d146f03c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f29ad9ae8f(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f29ad9ae8f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_62d809d146f03c(value, operands):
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

def _store_62d809d146f03c(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f29ad9ae8f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_62d809d146f03c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_378e741d4f361a():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dbd12d993a._empty_0

def _copy_378e741d4f361a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dbd12d993a(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dbd12d993a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_378e741d4f361a(value, operands):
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

def _store_378e741d4f361a(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dbd12d993a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_378e741d4f361a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_93a927081721da():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_12fe02b950._empty_0

def _copy_93a927081721da(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_12fe02b950(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_12fe02b950(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_93a927081721da(value, operands):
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

def _store_93a927081721da(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_12fe02b950) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_93a927081721da(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0af15a5a5dcaba():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_28e1d5a86a._empty_0

def _copy_0af15a5a5dcaba(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_28e1d5a86a(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_28e1d5a86a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0af15a5a5dcaba(value, operands):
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

def _store_0af15a5a5dcaba(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_28e1d5a86a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0af15a5a5dcaba(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3978e30ba098ad():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5ce836a516._empty_0

def _copy_3978e30ba098ad(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5ce836a516(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5ce836a516(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3978e30ba098ad(value, operands):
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

def _store_3978e30ba098ad(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_5ce836a516) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3978e30ba098ad(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7d988e0fa92602():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_822fc8e0c0._empty_0

def _copy_7d988e0fa92602(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_822fc8e0c0(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_822fc8e0c0(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7d988e0fa92602(value, operands):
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

def _store_7d988e0fa92602(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_822fc8e0c0) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7d988e0fa92602(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bfc9bfaeb19085():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2205417470._empty_0

def _copy_bfc9bfaeb19085(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2205417470(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2205417470(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bfc9bfaeb19085(value, operands):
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

def _store_bfc9bfaeb19085(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2205417470) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_bfc9bfaeb19085(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7193e65c49c125():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7f2ed52b05._empty_0

def _copy_7193e65c49c125(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7f2ed52b05(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7f2ed52b05(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7193e65c49c125(value, operands):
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

def _store_7193e65c49c125(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7f2ed52b05) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7193e65c49c125(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3ad660c7107e98():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f43bf36593._empty_0

def _copy_3ad660c7107e98(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f43bf36593(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f43bf36593(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3ad660c7107e98(value, operands):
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

def _store_3ad660c7107e98(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f43bf36593) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3ad660c7107e98(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7cb87da8440166():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ad40a59cd5._empty_0

def _copy_7cb87da8440166(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ad40a59cd5(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ad40a59cd5(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7cb87da8440166(value, operands):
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

def _store_7cb87da8440166(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ad40a59cd5) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7cb87da8440166(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d79afcf5c7e6a8():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f426bc03c9._empty_0

def _copy_d79afcf5c7e6a8(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f426bc03c9(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f426bc03c9(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d79afcf5c7e6a8(value, operands):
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

def _store_d79afcf5c7e6a8(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f426bc03c9) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d79afcf5c7e6a8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1fa76bf78339cd():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_379dc70442._empty_0

def _copy_1fa76bf78339cd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_379dc70442(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_379dc70442(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1fa76bf78339cd(value, operands):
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

def _store_1fa76bf78339cd(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_379dc70442) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_1fa76bf78339cd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_11f3a35caef516():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_11467df0f9._empty_0

def _copy_11f3a35caef516(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_11467df0f9(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_11467df0f9(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_11f3a35caef516(value, operands):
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

def _store_11f3a35caef516(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_11467df0f9) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_11f3a35caef516(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5fe850abbaa52b():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dc4b8d7987._empty_0

def _copy_5fe850abbaa52b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dc4b8d7987(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dc4b8d7987(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5fe850abbaa52b(value, operands):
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

def _store_5fe850abbaa52b(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_dc4b8d7987) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_5fe850abbaa52b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7bdf683e0679ca():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e49c510add._empty_0

def _copy_7bdf683e0679ca(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e49c510add(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e49c510add(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7bdf683e0679ca(value, operands):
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

def _store_7bdf683e0679ca(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e49c510add) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7bdf683e0679ca(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c0106cbf7615b4():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a0971d7fcd._empty_0

def _copy_c0106cbf7615b4(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a0971d7fcd(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a0971d7fcd(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c0106cbf7615b4(value, operands):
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

def _store_c0106cbf7615b4(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a0971d7fcd) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c0106cbf7615b4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1a2944cb98dfe1():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b18fff0abc._empty_0

def _copy_1a2944cb98dfe1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b18fff0abc(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b18fff0abc(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1a2944cb98dfe1(value, operands):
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

def _store_1a2944cb98dfe1(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b18fff0abc) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_1a2944cb98dfe1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_db3b08fb1da0fd():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a6d2db4193._empty_0

def _copy_db3b08fb1da0fd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a6d2db4193(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a6d2db4193(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_db3b08fb1da0fd(value, operands):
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

def _store_db3b08fb1da0fd(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a6d2db4193) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_db3b08fb1da0fd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f6f38c1e4357b2():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e90e32bbbc._empty_0

def _copy_f6f38c1e4357b2(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e90e32bbbc(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e90e32bbbc(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f6f38c1e4357b2(value, operands):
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

def _store_f6f38c1e4357b2(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e90e32bbbc) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f6f38c1e4357b2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bb564a16d5bb82():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_28537161cc._empty_0

def _copy_bb564a16d5bb82(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_28537161cc(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_28537161cc(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bb564a16d5bb82(value, operands):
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

def _store_bb564a16d5bb82(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_28537161cc) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_bb564a16d5bb82(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1a574f60d3644f():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b7ae03acd8._empty_0

def _copy_1a574f60d3644f(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b7ae03acd8(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b7ae03acd8(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1a574f60d3644f(value, operands):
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

def _store_1a574f60d3644f(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b7ae03acd8) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_1a574f60d3644f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_39cb8eca9cf727():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_790942b096._empty_0

def _copy_39cb8eca9cf727(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_790942b096(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_790942b096(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_39cb8eca9cf727(value, operands):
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

def _store_39cb8eca9cf727(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_790942b096) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_39cb8eca9cf727(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ebd1cf4d386db3():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c70fc5b385._empty_0

def _copy_ebd1cf4d386db3(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c70fc5b385(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c70fc5b385(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ebd1cf4d386db3(value, operands):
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

def _store_ebd1cf4d386db3(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c70fc5b385) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ebd1cf4d386db3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bfb3ce7ab1c6f9():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_06ab4696ca._empty_0

def _copy_bfb3ce7ab1c6f9(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_06ab4696ca(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_06ab4696ca(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bfb3ce7ab1c6f9(value, operands):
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

def _store_bfb3ce7ab1c6f9(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_06ab4696ca) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_bfb3ce7ab1c6f9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_750fa6fac83bfb():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4bb8b8cb8._empty_0

def _copy_750fa6fac83bfb(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4bb8b8cb8(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4bb8b8cb8(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_750fa6fac83bfb(value, operands):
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

def _store_750fa6fac83bfb(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_b4bb8b8cb8) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_750fa6fac83bfb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ac1abf87381df5():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c7e70763d4._empty_0

def _copy_ac1abf87381df5(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c7e70763d4(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c7e70763d4(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ac1abf87381df5(value, operands):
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

def _store_ac1abf87381df5(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c7e70763d4) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ac1abf87381df5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b5e070d393c450():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_53bb9dbd19._empty_0

def _copy_b5e070d393c450(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_53bb9dbd19(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_53bb9dbd19(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b5e070d393c450(value, operands):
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

def _store_b5e070d393c450(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_53bb9dbd19) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_b5e070d393c450(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_05a694582e3827():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_10131897aa._empty_0

def _copy_05a694582e3827(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_10131897aa(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_10131897aa(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_05a694582e3827(value, operands):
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

def _store_05a694582e3827(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_10131897aa) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_05a694582e3827(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d1693b16f0e906():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7146853384._empty_0

def _copy_d1693b16f0e906(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7146853384(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7146853384(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d1693b16f0e906(value, operands):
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

def _store_d1693b16f0e906(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_7146853384) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d1693b16f0e906(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7b500cb13233cb():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_997cb7d712._empty_0

def _copy_7b500cb13233cb(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_997cb7d712(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_997cb7d712(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7b500cb13233cb(value, operands):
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

def _store_7b500cb13233cb(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_997cb7d712) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7b500cb13233cb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4d0fd1400a08fb():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_41b6d6e120._empty_0

def _copy_4d0fd1400a08fb(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_41b6d6e120(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_41b6d6e120(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4d0fd1400a08fb(value, operands):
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

def _store_4d0fd1400a08fb(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_41b6d6e120) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_4d0fd1400a08fb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_616d6d54c762e2():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_bf2a44c772._empty_0

def _copy_616d6d54c762e2(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_bf2a44c772(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_bf2a44c772(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_616d6d54c762e2(value, operands):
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

def _store_616d6d54c762e2(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_bf2a44c772) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_616d6d54c762e2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d88a136e4f69b9():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e83b86b06e._empty_0

def _copy_d88a136e4f69b9(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e83b86b06e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e83b86b06e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d88a136e4f69b9(value, operands):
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

def _store_d88a136e4f69b9(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e83b86b06e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d88a136e4f69b9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c549e40e1aa953():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f56566cab7._empty_0

def _copy_c549e40e1aa953(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f56566cab7(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f56566cab7(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c549e40e1aa953(value, operands):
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

def _store_c549e40e1aa953(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f56566cab7) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c549e40e1aa953(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_467f6e01b140c3():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8dfa4a2709._empty_0

def _copy_467f6e01b140c3(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8dfa4a2709(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8dfa4a2709(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_467f6e01b140c3(value, operands):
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

def _store_467f6e01b140c3(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8dfa4a2709) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_467f6e01b140c3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f28e6aecc9192d():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2ff6295dbb._empty_0

def _copy_f28e6aecc9192d(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2ff6295dbb(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2ff6295dbb(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f28e6aecc9192d(value, operands):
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

def _store_f28e6aecc9192d(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_2ff6295dbb) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f28e6aecc9192d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6d4adae42b0bdd():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f2722ac55e._empty_0

def _copy_6d4adae42b0bdd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f2722ac55e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f2722ac55e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6d4adae42b0bdd(value, operands):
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

def _store_6d4adae42b0bdd(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f2722ac55e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6d4adae42b0bdd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3caa8e31376072():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_628cad13e2._empty_0

def _copy_3caa8e31376072(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_628cad13e2(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_628cad13e2(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3caa8e31376072(value, operands):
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

def _store_3caa8e31376072(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_628cad13e2) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3caa8e31376072(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0d8fa4395b8cd7():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c62e16f515._empty_0

def _copy_0d8fa4395b8cd7(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c62e16f515(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c62e16f515(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0d8fa4395b8cd7(value, operands):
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

def _store_0d8fa4395b8cd7(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_c62e16f515) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0d8fa4395b8cd7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_856384afe189e7():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ca82d3706a._empty_0

def _copy_856384afe189e7(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ca82d3706a(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ca82d3706a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_856384afe189e7(value, operands):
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

def _store_856384afe189e7(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_ca82d3706a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_856384afe189e7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fd67595d2347b4():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1afb09a3d2._empty_0

def _copy_fd67595d2347b4(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1afb09a3d2(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1afb09a3d2(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fd67595d2347b4(value, operands):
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

def _store_fd67595d2347b4(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_1afb09a3d2) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_fd67595d2347b4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_94f750ca3fbc9a():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4830aff534._empty_0

def _copy_94f750ca3fbc9a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4830aff534(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4830aff534(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_94f750ca3fbc9a(value, operands):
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

def _store_94f750ca3fbc9a(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4830aff534) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_94f750ca3fbc9a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a7ebb7c400f8dd():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f67e0de0ab._empty_0

def _copy_a7ebb7c400f8dd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f67e0de0ab(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f67e0de0ab(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a7ebb7c400f8dd(value, operands):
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

def _store_a7ebb7c400f8dd(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f67e0de0ab) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a7ebb7c400f8dd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_cfa524a767b036():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_114d349f96._empty_0

def _copy_cfa524a767b036(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_114d349f96(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_114d349f96(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_cfa524a767b036(value, operands):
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

def _store_cfa524a767b036(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_114d349f96) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_cfa524a767b036(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_cf37f2bdeabc78():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f0d497c78a._empty_0

def _copy_cf37f2bdeabc78(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f0d497c78a(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f0d497c78a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_cf37f2bdeabc78(value, operands):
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

def _store_cf37f2bdeabc78(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_f0d497c78a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_cf37f2bdeabc78(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6772be5b6c3acd():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8ac34310f9._empty_0

def _copy_6772be5b6c3acd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8ac34310f9(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8ac34310f9(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6772be5b6c3acd(value, operands):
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

def _store_6772be5b6c3acd(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_8ac34310f9) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6772be5b6c3acd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5c2749d7e3054a():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_09af6601fe._empty_0

def _copy_5c2749d7e3054a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_09af6601fe(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_09af6601fe(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5c2749d7e3054a(value, operands):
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

def _store_5c2749d7e3054a(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_09af6601fe) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_5c2749d7e3054a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_00c92157655c01():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e7e69c3e16._empty_0

def _copy_00c92157655c01(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e7e69c3e16(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e7e69c3e16(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_00c92157655c01(value, operands):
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

def _store_00c92157655c01(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e7e69c3e16) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_00c92157655c01(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7435928e860e59():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_122051d330._empty_0

def _copy_7435928e860e59(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_122051d330(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_122051d330(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7435928e860e59(value, operands):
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

def _store_7435928e860e59(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_122051d330) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7435928e860e59(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_36197a21fe19c1():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a17cc64c7f._empty_0

def _copy_36197a21fe19c1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a17cc64c7f(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a17cc64c7f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_36197a21fe19c1(value, operands):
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

def _store_36197a21fe19c1(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_a17cc64c7f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_36197a21fe19c1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b94f7990732e71():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e0fc24ed05._empty_0

def _copy_b94f7990732e71(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e0fc24ed05(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e0fc24ed05(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b94f7990732e71(value, operands):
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

def _store_b94f7990732e71(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_e0fc24ed05) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_b94f7990732e71(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fff314b0e86953():
    return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4da6cc19b9._empty_0

def _copy_fff314b0e86953(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4da6cc19b9(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4da6cc19b9(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fff314b0e86953(value, operands):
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

def _store_fff314b0e86953(previous, value):
    if not isinstance(previous, unit_ad1326b8da31.Type____npm_cache_packages_6346c0473e77961102_4da6cc19b9) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_fff314b0e86953(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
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

def _zero_f2ec63e85e729d():
    return None

def _copy_f2ec63e85e729d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_f2ec63e85e729d(previous, value):
    return value

def _equal_f2ec63e85e729d(left, right):
    return left == right

def _zero_52b05ad88bf5b7():
    return None

def _copy_52b05ad88bf5b7(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_52b05ad88bf5b7(previous, value):
    return value

def _equal_52b05ad88bf5b7(left, right):
    return left == right

def _zero_789c2abe4fd50d():
    return None

def _copy_789c2abe4fd50d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_789c2abe4fd50d(previous, value):
    return value

def _equal_789c2abe4fd50d(left, right):
    return left == right

def _zero_78fe137819865d():
    return 0

def _copy_78fe137819865d(value, deep=False):
    return value

def _store_78fe137819865d(previous, value):
    return value

def _equal_78fe137819865d(left, right):
    return left == right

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

def _zero_e71aee67702b22():
    return unit_8b4e7dbbc4ec.Type_t2p_rt_commonjs_ts_JsCommonJsFrame_2722__501ffdabe2(_zero_722c8d56560652(), _zero_a3171f24c2de0e(), _zero_a3171f24c2de0e(), _zero_a3171f24c2de0e(), _zero_722c8d56560652(), _zero_722c8d56560652())

def _copy_e71aee67702b22(value, deep=False):
    return unit_8b4e7dbbc4ec.Type_t2p_rt_commonjs_ts_JsCommonJsFrame_2722__501ffdabe2(_copy_722c8d56560652(value._read(0), deep), _copy_a3171f24c2de0e(value._read(1), deep), _copy_a3171f24c2de0e(value._read(2), deep), _copy_a3171f24c2de0e(value._read(3), deep), _copy_722c8d56560652(value._read(4), deep), _copy_722c8d56560652(value._read(5), deep))

def _store_e71aee67702b22(previous, value):
    if not isinstance(previous, unit_8b4e7dbbc4ec.Type_t2p_rt_commonjs_ts_JsCommonJsFrame_2722__501ffdabe2):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_722c8d56560652(previous._peek(4), field4))
    previous._write(5, _store_722c8d56560652(previous._peek(5), field5))
    return previous

def _equal_e71aee67702b22(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_a3171f24c2de0e(left._read(1), right._read(1)) and _equal_a3171f24c2de0e(left._read(2), right._read(2)) and _equal_a3171f24c2de0e(left._read(3), right._read(3)) and _equal_722c8d56560652(left._read(4), right._read(4)) and _equal_722c8d56560652(left._read(5), right._read(5))

def _zero_935d7b3ac1a3cd():
    return unit_8b4e7dbbc4ec.Type_t2p_rt_commonjs_ts_JsCommonJsModule_3048_bbf88f663d(_zero_f2ec63e85e729d(), _zero_52b05ad88bf5b7(), _zero_606eb16ba01ebb(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_935d7b3ac1a3cd(value, deep=False):
    return unit_8b4e7dbbc4ec.Type_t2p_rt_commonjs_ts_JsCommonJsModule_3048_bbf88f663d(_copy_f2ec63e85e729d(value._read(0), deep), _copy_52b05ad88bf5b7(value._read(1), deep), _copy_606eb16ba01ebb(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep))

def _store_935d7b3ac1a3cd(previous, value):
    if not isinstance(previous, unit_8b4e7dbbc4ec.Type_t2p_rt_commonjs_ts_JsCommonJsModule_3048_bbf88f663d):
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

def _equal_935d7b3ac1a3cd(left, right):
    return _equal_f2ec63e85e729d(left._read(0), right._read(0)) and _equal_52b05ad88bf5b7(left._read(1), right._read(1)) and _equal_606eb16ba01ebb(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5))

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

def _zero_a3171f24c2de0e():
    return None

def _copy_a3171f24c2de0e(value, deep=False):
    return value

def _store_a3171f24c2de0e(previous, value):
    return value

def _equal_a3171f24c2de0e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_44ed14dc475402():
    return None

def _copy_44ed14dc475402(value, deep=False):
    return value

def _store_44ed14dc475402(previous, value):
    return value

def _equal_44ed14dc475402(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_44c88f04819b62():
    return None

def _copy_44c88f04819b62(value, deep=False):
    return value

def _store_44c88f04819b62(previous, value):
    return value

def _equal_44c88f04819b62(left, right):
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

def _zero_870fcc7e178af6():
    return None

def _copy_870fcc7e178af6(value, deep=False):
    return value

def _store_870fcc7e178af6(previous, value):
    return value

def _equal_870fcc7e178af6(left, right):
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

def _zero_90a496ecf91ce3():
    return None

def _copy_90a496ecf91ce3(value, deep=False):
    return value

def _store_90a496ecf91ce3(previous, value):
    return value

def _equal_90a496ecf91ce3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_606eb16ba01ebb():
    return None

def _copy_606eb16ba01ebb(value, deep=False):
    return value

def _store_606eb16ba01ebb(previous, value):
    return value

def _equal_606eb16ba01ebb(left, right):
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

def _zero_fff652376d3717():
    return _Vector([], 0)

def _copy_fff652376d3717(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_a3171f24c2de0e(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_fff652376d3717(previous, value):
    return value

def _equal_fff652376d3717(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_a3171f24c2de0e(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_bc7e50cb151b3a():
    return _Vector([], 0)

def _copy_bc7e50cb151b3a(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_44ed14dc475402(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_bc7e50cb151b3a(previous, value):
    return value

def _equal_bc7e50cb151b3a(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_44ed14dc475402(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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
