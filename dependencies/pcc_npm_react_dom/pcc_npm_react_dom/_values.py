from pcc_npm_react_dom._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
from pcc_npm_react_dom.units.cjs.react_dom_production_min_1ee9c7518e import types as unit_86c4d471a373
from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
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

def _zero_138cee5de985a3():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_d322259f85._empty_0

def _copy_138cee5de985a3(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_d322259f85(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_d322259f85(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_138cee5de985a3(value, operands):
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

def _store_138cee5de985a3(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_d322259f85) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_138cee5de985a3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e53d7f215ba40e():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_3e396165be._empty_0

def _copy_e53d7f215ba40e(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_3e396165be(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_3e396165be(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e53d7f215ba40e(value, operands):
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

def _store_e53d7f215ba40e(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_3e396165be) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e53d7f215ba40e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_810907cf54a739():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7c9ebc22db._empty_0

def _copy_810907cf54a739(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7c9ebc22db(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7c9ebc22db(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_810907cf54a739(value, operands):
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

def _store_810907cf54a739(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7c9ebc22db) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_810907cf54a739(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_72eb984c2d968e():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_be5a9e2320._empty_0

def _copy_72eb984c2d968e(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_be5a9e2320(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_be5a9e2320(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_72eb984c2d968e(value, operands):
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

def _store_72eb984c2d968e(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_be5a9e2320) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_72eb984c2d968e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dfacf5a4c32283():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f85d39df7f._empty_0

def _copy_dfacf5a4c32283(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f85d39df7f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f85d39df7f(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dfacf5a4c32283(value, operands):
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

def _store_dfacf5a4c32283(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f85d39df7f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_dfacf5a4c32283(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2c5997c4305bfa():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9ab6cd628e._empty_0

def _copy_2c5997c4305bfa(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9ab6cd628e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9ab6cd628e(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2c5997c4305bfa(value, operands):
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

def _store_2c5997c4305bfa(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9ab6cd628e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_2c5997c4305bfa(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8d73d4f45f789e():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9fb2fa5324._empty_0

def _copy_8d73d4f45f789e(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9fb2fa5324(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9fb2fa5324(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8d73d4f45f789e(value, operands):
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

def _store_8d73d4f45f789e(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9fb2fa5324) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8d73d4f45f789e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d894fc936b90ff():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0a53f64521._empty_0

def _copy_d894fc936b90ff(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0a53f64521(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0a53f64521(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d894fc936b90ff(value, operands):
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

def _store_d894fc936b90ff(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0a53f64521) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d894fc936b90ff(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a0c6a9af859579():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4b984010fd._empty_0

def _copy_a0c6a9af859579(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4b984010fd(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4b984010fd(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a0c6a9af859579(value, operands):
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

def _store_a0c6a9af859579(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4b984010fd) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a0c6a9af859579(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_eb5eec3701c53b():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_eccc9a2cd9._empty_0

def _copy_eb5eec3701c53b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_eccc9a2cd9(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_eccc9a2cd9(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_eb5eec3701c53b(value, operands):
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

def _store_eb5eec3701c53b(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_eccc9a2cd9) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_eb5eec3701c53b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7897c5384017a6():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_edfa83e094._empty_0

def _copy_7897c5384017a6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_edfa83e094(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_edfa83e094(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7897c5384017a6(value, operands):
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

def _store_7897c5384017a6(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_edfa83e094) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7897c5384017a6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e0e0a254a66aec():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_dabb208f42._empty_0

def _copy_e0e0a254a66aec(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_dabb208f42(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_dabb208f42(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e0e0a254a66aec(value, operands):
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

def _store_e0e0a254a66aec(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_dabb208f42) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e0e0a254a66aec(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4570477fa84bc8():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_bc6aa83c9a._empty_0

def _copy_4570477fa84bc8(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_bc6aa83c9a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_bc6aa83c9a(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4570477fa84bc8(value, operands):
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

def _store_4570477fa84bc8(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_bc6aa83c9a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_4570477fa84bc8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6753a11d2585ec():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_beec2aa8a2._empty_0

def _copy_6753a11d2585ec(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_beec2aa8a2(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_beec2aa8a2(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6753a11d2585ec(value, operands):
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

def _store_6753a11d2585ec(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_beec2aa8a2) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6753a11d2585ec(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6d014b1dd2171d():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2e6303a483._empty_0

def _copy_6d014b1dd2171d(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2e6303a483(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2e6303a483(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6d014b1dd2171d(value, operands):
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

def _store_6d014b1dd2171d(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2e6303a483) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6d014b1dd2171d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8460849844490f():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f63c1daf88._empty_0

def _copy_8460849844490f(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f63c1daf88(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f63c1daf88(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8460849844490f(value, operands):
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

def _store_8460849844490f(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f63c1daf88) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8460849844490f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7f61c430d620cf():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_972ab5c8b0._empty_0

def _copy_7f61c430d620cf(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_972ab5c8b0(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_972ab5c8b0(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7f61c430d620cf(value, operands):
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

def _store_7f61c430d620cf(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_972ab5c8b0) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7f61c430d620cf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ec8c7f6fc04891():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2550824805._empty_0

def _copy_ec8c7f6fc04891(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2550824805(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2550824805(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ec8c7f6fc04891(value, operands):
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

def _store_ec8c7f6fc04891(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2550824805) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ec8c7f6fc04891(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9473a98a6200c5():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1277640c14._empty_0

def _copy_9473a98a6200c5(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1277640c14(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1277640c14(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9473a98a6200c5(value, operands):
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

def _store_9473a98a6200c5(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1277640c14) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_9473a98a6200c5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_43e6c6f4e83fff():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b6fc8f73dd._empty_0

def _copy_43e6c6f4e83fff(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b6fc8f73dd(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b6fc8f73dd(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_43e6c6f4e83fff(value, operands):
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

def _store_43e6c6f4e83fff(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b6fc8f73dd) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_43e6c6f4e83fff(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_83b79fb5985964():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_a36c4f21aa._empty_0

def _copy_83b79fb5985964(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_a36c4f21aa(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_a36c4f21aa(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_83b79fb5985964(value, operands):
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

def _store_83b79fb5985964(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_a36c4f21aa) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_83b79fb5985964(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8ed63b2bfa2b71():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_94f98ed7a2._empty_0

def _copy_8ed63b2bfa2b71(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_94f98ed7a2(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_94f98ed7a2(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8ed63b2bfa2b71(value, operands):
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

def _store_8ed63b2bfa2b71(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_94f98ed7a2) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8ed63b2bfa2b71(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_319abcdd4aa06c():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9446e748f6._empty_0

def _copy_319abcdd4aa06c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9446e748f6(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9446e748f6(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_319abcdd4aa06c(value, operands):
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

def _store_319abcdd4aa06c(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9446e748f6) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_319abcdd4aa06c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a5ce93eb3e5d4a():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_67ec393da0._empty_0

def _copy_a5ce93eb3e5d4a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_67ec393da0(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_67ec393da0(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a5ce93eb3e5d4a(value, operands):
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

def _store_a5ce93eb3e5d4a(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_67ec393da0) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a5ce93eb3e5d4a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e86657072e73d5():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_84cbb339e3._empty_0

def _copy_e86657072e73d5(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_84cbb339e3(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_84cbb339e3(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e86657072e73d5(value, operands):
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

def _store_e86657072e73d5(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_84cbb339e3) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e86657072e73d5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a3bc5824123440():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2d6346b652._empty_0

def _copy_a3bc5824123440(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2d6346b652(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2d6346b652(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a3bc5824123440(value, operands):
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

def _store_a3bc5824123440(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_2d6346b652) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a3bc5824123440(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_02492cdf14b1a1():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_fd520ec096._empty_0

def _copy_02492cdf14b1a1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_fd520ec096(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_fd520ec096(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_02492cdf14b1a1(value, operands):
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

def _store_02492cdf14b1a1(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_fd520ec096) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_02492cdf14b1a1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_70250248d8a974():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_343d64fe05._empty_0

def _copy_70250248d8a974(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_343d64fe05(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_343d64fe05(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_70250248d8a974(value, operands):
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

def _store_70250248d8a974(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_343d64fe05) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_70250248d8a974(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_81235bbe8d4cde():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b805f163fe._empty_0

def _copy_81235bbe8d4cde(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b805f163fe(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b805f163fe(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_81235bbe8d4cde(value, operands):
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

def _store_81235bbe8d4cde(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b805f163fe) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_81235bbe8d4cde(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_42bf3fbae217d6():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_a61e41af57._empty_0

def _copy_42bf3fbae217d6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_a61e41af57(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_a61e41af57(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_42bf3fbae217d6(value, operands):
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

def _store_42bf3fbae217d6(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_a61e41af57) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_42bf3fbae217d6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_eeb3a8e7864bf9():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1ca5c0641d._empty_0

def _copy_eeb3a8e7864bf9(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1ca5c0641d(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1ca5c0641d(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_eeb3a8e7864bf9(value, operands):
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

def _store_eeb3a8e7864bf9(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1ca5c0641d) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_eeb3a8e7864bf9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3e87d75206f7ad():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_baebe9bd95._empty_0

def _copy_3e87d75206f7ad(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_baebe9bd95(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_baebe9bd95(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3e87d75206f7ad(value, operands):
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

def _store_3e87d75206f7ad(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_baebe9bd95) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3e87d75206f7ad(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e657ead1857cf7():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4b6c5578a1._empty_0

def _copy_e657ead1857cf7(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4b6c5578a1(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4b6c5578a1(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e657ead1857cf7(value, operands):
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

def _store_e657ead1857cf7(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4b6c5578a1) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e657ead1857cf7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_708fff2fb590d1():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_89dec76e05._empty_0

def _copy_708fff2fb590d1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_89dec76e05(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_89dec76e05(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_708fff2fb590d1(value, operands):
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

def _store_708fff2fb590d1(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_89dec76e05) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_708fff2fb590d1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_de2c301f33da73():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4ef4e9658e._empty_0

def _copy_de2c301f33da73(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4ef4e9658e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4ef4e9658e(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_de2c301f33da73(value, operands):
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

def _store_de2c301f33da73(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4ef4e9658e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_de2c301f33da73(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4dd6e69e8496a4():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_009cfd271b._empty_0

def _copy_4dd6e69e8496a4(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_009cfd271b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_009cfd271b(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4dd6e69e8496a4(value, operands):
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

def _store_4dd6e69e8496a4(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_009cfd271b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_4dd6e69e8496a4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1db9f5e0f320a8():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_8589f5eb22._empty_0

def _copy_1db9f5e0f320a8(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_8589f5eb22(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_8589f5eb22(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1db9f5e0f320a8(value, operands):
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

def _store_1db9f5e0f320a8(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_8589f5eb22) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_1db9f5e0f320a8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fbed7b3c7d5814():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_d2a61509a7._empty_0

def _copy_fbed7b3c7d5814(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_d2a61509a7(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_d2a61509a7(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fbed7b3c7d5814(value, operands):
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

def _store_fbed7b3c7d5814(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_d2a61509a7) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_fbed7b3c7d5814(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1079df901f50ed():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5a6d81060a._empty_0

def _copy_1079df901f50ed(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5a6d81060a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5a6d81060a(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1079df901f50ed(value, operands):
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

def _store_1079df901f50ed(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5a6d81060a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_1079df901f50ed(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4608ef95da5d07():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_16558ca78c._empty_0

def _copy_4608ef95da5d07(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_16558ca78c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_16558ca78c(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4608ef95da5d07(value, operands):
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

def _store_4608ef95da5d07(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_16558ca78c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_4608ef95da5d07(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8a06632af82a02():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_703d980d31._empty_0

def _copy_8a06632af82a02(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_703d980d31(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_703d980d31(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8a06632af82a02(value, operands):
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

def _store_8a06632af82a02(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_703d980d31) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8a06632af82a02(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c9846057876bfd():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f00a5b30b._empty_0

def _copy_c9846057876bfd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f00a5b30b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f00a5b30b(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c9846057876bfd(value, operands):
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

def _store_c9846057876bfd(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f00a5b30b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c9846057876bfd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_10e27565004110():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_64e9be956f._empty_0

def _copy_10e27565004110(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_64e9be956f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_64e9be956f(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_10e27565004110(value, operands):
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

def _store_10e27565004110(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_64e9be956f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_10e27565004110(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c6183ba44fb634():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_67a1cbe8c6._empty_0

def _copy_c6183ba44fb634(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_67a1cbe8c6(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_67a1cbe8c6(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c6183ba44fb634(value, operands):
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

def _store_c6183ba44fb634(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_67a1cbe8c6) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c6183ba44fb634(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e8867c79f0b3f9():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_02f08a0b5f._empty_0

def _copy_e8867c79f0b3f9(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_02f08a0b5f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_02f08a0b5f(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e8867c79f0b3f9(value, operands):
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

def _store_e8867c79f0b3f9(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_02f08a0b5f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e8867c79f0b3f9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c0cd36a0750ad0():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_adcc327b9d._empty_0

def _copy_c0cd36a0750ad0(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_adcc327b9d(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_adcc327b9d(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c0cd36a0750ad0(value, operands):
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

def _store_c0cd36a0750ad0(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_adcc327b9d) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c0cd36a0750ad0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9decb3fb528fdf():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7e21bdfc5e._empty_0

def _copy_9decb3fb528fdf(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7e21bdfc5e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7e21bdfc5e(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9decb3fb528fdf(value, operands):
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

def _store_9decb3fb528fdf(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7e21bdfc5e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_9decb3fb528fdf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_036e006d49889c():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0cfaf9c8b3._empty_0

def _copy_036e006d49889c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0cfaf9c8b3(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0cfaf9c8b3(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_036e006d49889c(value, operands):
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

def _store_036e006d49889c(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0cfaf9c8b3) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_036e006d49889c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4db3099a59f879():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_23e4f068fd._empty_0

def _copy_4db3099a59f879(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_23e4f068fd(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_23e4f068fd(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4db3099a59f879(value, operands):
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

def _store_4db3099a59f879(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_23e4f068fd) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_4db3099a59f879(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0c7e473ee99535():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f1a31bad2e._empty_0

def _copy_0c7e473ee99535(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f1a31bad2e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f1a31bad2e(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0c7e473ee99535(value, operands):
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

def _store_0c7e473ee99535(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f1a31bad2e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0c7e473ee99535(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_702cfbb52c1fde():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_cb4861880d._empty_0

def _copy_702cfbb52c1fde(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_cb4861880d(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_cb4861880d(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_702cfbb52c1fde(value, operands):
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

def _store_702cfbb52c1fde(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_cb4861880d) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_702cfbb52c1fde(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_89b67d51818d00():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b20d4c285f._empty_0

def _copy_89b67d51818d00(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b20d4c285f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b20d4c285f(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_89b67d51818d00(value, operands):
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

def _store_89b67d51818d00(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b20d4c285f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_89b67d51818d00(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e5bf49c5979c00():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_87cb23602c._empty_0

def _copy_e5bf49c5979c00(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_87cb23602c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_87cb23602c(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e5bf49c5979c00(value, operands):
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

def _store_e5bf49c5979c00(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_87cb23602c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e5bf49c5979c00(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3f47143b097820():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_89818892ca._empty_0

def _copy_3f47143b097820(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_89818892ca(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_89818892ca(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3f47143b097820(value, operands):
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

def _store_3f47143b097820(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_89818892ca) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3f47143b097820(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0aae798bd04f7c():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b4b854d5ef._empty_0

def _copy_0aae798bd04f7c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b4b854d5ef(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b4b854d5ef(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0aae798bd04f7c(value, operands):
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

def _store_0aae798bd04f7c(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b4b854d5ef) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0aae798bd04f7c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a160995eb85407():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_dee246308b._empty_0

def _copy_a160995eb85407(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_dee246308b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_dee246308b(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a160995eb85407(value, operands):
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

def _store_a160995eb85407(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_dee246308b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a160995eb85407(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fb2a9daf04cb0d():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f772fc00b4._empty_0

def _copy_fb2a9daf04cb0d(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f772fc00b4(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f772fc00b4(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fb2a9daf04cb0d(value, operands):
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

def _store_fb2a9daf04cb0d(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f772fc00b4) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_fb2a9daf04cb0d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f9a2a5117618e2():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9a5db60ed7._empty_0

def _copy_f9a2a5117618e2(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9a5db60ed7(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9a5db60ed7(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f9a2a5117618e2(value, operands):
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

def _store_f9a2a5117618e2(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9a5db60ed7) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f9a2a5117618e2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2bd7bb3e8146eb():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f305da8eb3._empty_0

def _copy_2bd7bb3e8146eb(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f305da8eb3(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f305da8eb3(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2bd7bb3e8146eb(value, operands):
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

def _store_2bd7bb3e8146eb(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f305da8eb3) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_2bd7bb3e8146eb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_be69062d9ea262():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5933dacb45._empty_0

def _copy_be69062d9ea262(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5933dacb45(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5933dacb45(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_be69062d9ea262(value, operands):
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

def _store_be69062d9ea262(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5933dacb45) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_be69062d9ea262(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e3b10b8262d5f4():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b3c8ba92db._empty_0

def _copy_e3b10b8262d5f4(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b3c8ba92db(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b3c8ba92db(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e3b10b8262d5f4(value, operands):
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

def _store_e3b10b8262d5f4(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_b3c8ba92db) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e3b10b8262d5f4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ab7169183a00ed():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_76f06e06fe._empty_0

def _copy_ab7169183a00ed(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_76f06e06fe(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_76f06e06fe(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ab7169183a00ed(value, operands):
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

def _store_ab7169183a00ed(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_76f06e06fe) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ab7169183a00ed(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ec4d6451cb3df1():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_02069c1616._empty_0

def _copy_ec4d6451cb3df1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_02069c1616(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_02069c1616(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ec4d6451cb3df1(value, operands):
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

def _store_ec4d6451cb3df1(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_02069c1616) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ec4d6451cb3df1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f34071a5046dc0():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_94cb2c846c._empty_0

def _copy_f34071a5046dc0(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_94cb2c846c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_94cb2c846c(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f34071a5046dc0(value, operands):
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

def _store_f34071a5046dc0(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_94cb2c846c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f34071a5046dc0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8db5c140194de7():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9b8b9cfd8a._empty_0

def _copy_8db5c140194de7(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9b8b9cfd8a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9b8b9cfd8a(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8db5c140194de7(value, operands):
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

def _store_8db5c140194de7(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9b8b9cfd8a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8db5c140194de7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_33d2d8f4f5dcb1():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_eee679aa6a._empty_0

def _copy_33d2d8f4f5dcb1(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_eee679aa6a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_eee679aa6a(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_33d2d8f4f5dcb1(value, operands):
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

def _store_33d2d8f4f5dcb1(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_eee679aa6a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_33d2d8f4f5dcb1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_93921bb1f4fc11():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1467648dcd._empty_0

def _copy_93921bb1f4fc11(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1467648dcd(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1467648dcd(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_93921bb1f4fc11(value, operands):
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

def _store_93921bb1f4fc11(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1467648dcd) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_93921bb1f4fc11(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0d8cac8ba43c41():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_30607e7794._empty_0

def _copy_0d8cac8ba43c41(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_30607e7794(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_30607e7794(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0d8cac8ba43c41(value, operands):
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

def _store_0d8cac8ba43c41(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_30607e7794) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_0d8cac8ba43c41(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_62774514fbdc49():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_645d3c9f75._empty_0

def _copy_62774514fbdc49(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_645d3c9f75(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_645d3c9f75(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_62774514fbdc49(value, operands):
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

def _store_62774514fbdc49(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_645d3c9f75) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_62774514fbdc49(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d8ef6775e22869():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_42da7bd90a._empty_0

def _copy_d8ef6775e22869(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_42da7bd90a(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_42da7bd90a(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d8ef6775e22869(value, operands):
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

def _store_d8ef6775e22869(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_42da7bd90a) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d8ef6775e22869(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bb871760c26817():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_26e813fe94._empty_0

def _copy_bb871760c26817(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_26e813fe94(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_26e813fe94(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bb871760c26817(value, operands):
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

def _store_bb871760c26817(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_26e813fe94) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_bb871760c26817(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9934bf0710b917():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_c477aaaeae._empty_0

def _copy_9934bf0710b917(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_c477aaaeae(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_c477aaaeae(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9934bf0710b917(value, operands):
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

def _store_9934bf0710b917(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_c477aaaeae) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_9934bf0710b917(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6cd329e281f3c5():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_efc9589dcb._empty_0

def _copy_6cd329e281f3c5(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_efc9589dcb(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_efc9589dcb(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6cd329e281f3c5(value, operands):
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

def _store_6cd329e281f3c5(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_efc9589dcb) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6cd329e281f3c5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d47a8434a01a5d():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_670c19ad9c._empty_0

def _copy_d47a8434a01a5d(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_670c19ad9c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_670c19ad9c(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d47a8434a01a5d(value, operands):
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

def _store_d47a8434a01a5d(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_670c19ad9c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d47a8434a01a5d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_91d5a2bc49c5f8():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_34b48ef0b7._empty_0

def _copy_91d5a2bc49c5f8(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_34b48ef0b7(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_34b48ef0b7(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_91d5a2bc49c5f8(value, operands):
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

def _store_91d5a2bc49c5f8(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_34b48ef0b7) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_91d5a2bc49c5f8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9f1f95223999be():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_559d2c1358._empty_0

def _copy_9f1f95223999be(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_559d2c1358(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_559d2c1358(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9f1f95223999be(value, operands):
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

def _store_9f1f95223999be(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_559d2c1358) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_9f1f95223999be(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_be58a0d03c75b6():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ffaa9b682c._empty_0

def _copy_be58a0d03c75b6(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ffaa9b682c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ffaa9b682c(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_be58a0d03c75b6(value, operands):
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

def _store_be58a0d03c75b6(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ffaa9b682c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_be58a0d03c75b6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3fe2876869ef3e():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_046b1f2255._empty_0

def _copy_3fe2876869ef3e(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_046b1f2255(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_046b1f2255(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3fe2876869ef3e(value, operands):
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

def _store_3fe2876869ef3e(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_046b1f2255) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3fe2876869ef3e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_46eca14bb72d4c():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_069c5fef1b._empty_0

def _copy_46eca14bb72d4c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_069c5fef1b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_069c5fef1b(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_46eca14bb72d4c(value, operands):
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

def _store_46eca14bb72d4c(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_069c5fef1b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_46eca14bb72d4c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_65d485869b370b():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ab2485861e._empty_0

def _copy_65d485869b370b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ab2485861e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ab2485861e(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_65d485869b370b(value, operands):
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

def _store_65d485869b370b(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ab2485861e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_65d485869b370b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fb1d1b4a0a62c3():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_49f68771fe._empty_0

def _copy_fb1d1b4a0a62c3(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_49f68771fe(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_49f68771fe(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fb1d1b4a0a62c3(value, operands):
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

def _store_fb1d1b4a0a62c3(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_49f68771fe) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_fb1d1b4a0a62c3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dc30be3c5af85f():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ee20d92e5f._empty_0

def _copy_dc30be3c5af85f(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ee20d92e5f(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ee20d92e5f(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dc30be3c5af85f(value, operands):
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

def _store_dc30be3c5af85f(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_ee20d92e5f) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_dc30be3c5af85f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dc98d83e323f08():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_25ed4af648._empty_0

def _copy_dc98d83e323f08(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_25ed4af648(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_25ed4af648(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dc98d83e323f08(value, operands):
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

def _store_dc98d83e323f08(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_25ed4af648) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_dc98d83e323f08(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e5a3efee3147f9():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1db201d26e._empty_0

def _copy_e5a3efee3147f9(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1db201d26e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1db201d26e(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e5a3efee3147f9(value, operands):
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

def _store_e5a3efee3147f9(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1db201d26e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e5a3efee3147f9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c7114d9de2d0ba():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_c4c2650dd2._empty_0

def _copy_c7114d9de2d0ba(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_c4c2650dd2(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_c4c2650dd2(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c7114d9de2d0ba(value, operands):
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

def _store_c7114d9de2d0ba(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_c4c2650dd2) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c7114d9de2d0ba(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dcca3a84fb710c():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_822cfd4571._empty_0

def _copy_dcca3a84fb710c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_822cfd4571(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_822cfd4571(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dcca3a84fb710c(value, operands):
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

def _store_dcca3a84fb710c(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_822cfd4571) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_dcca3a84fb710c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5aaff1efbd8f1b():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9d47cad665._empty_0

def _copy_5aaff1efbd8f1b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9d47cad665(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9d47cad665(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5aaff1efbd8f1b(value, operands):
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

def _store_5aaff1efbd8f1b(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9d47cad665) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_5aaff1efbd8f1b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f494527b703738():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_6f49dbcdc9._empty_0

def _copy_f494527b703738(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_6f49dbcdc9(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_6f49dbcdc9(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f494527b703738(value, operands):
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

def _store_f494527b703738(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_6f49dbcdc9) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f494527b703738(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d706737509090c():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f751020aff._empty_0

def _copy_d706737509090c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f751020aff(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f751020aff(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d706737509090c(value, operands):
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

def _store_d706737509090c(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_f751020aff) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d706737509090c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a9e13fb81f66ad():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_bd6a286540._empty_0

def _copy_a9e13fb81f66ad(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_bd6a286540(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_bd6a286540(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a9e13fb81f66ad(value, operands):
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

def _store_a9e13fb81f66ad(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_bd6a286540) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a9e13fb81f66ad(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bbfc0903fff801():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_16470fd859._empty_0

def _copy_bbfc0903fff801(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_16470fd859(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_16470fd859(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bbfc0903fff801(value, operands):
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

def _store_bbfc0903fff801(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_16470fd859) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_bbfc0903fff801(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f1eedc32ee0dc8():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_52eeba28de._empty_0

def _copy_f1eedc32ee0dc8(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_52eeba28de(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_52eeba28de(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f1eedc32ee0dc8(value, operands):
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

def _store_f1eedc32ee0dc8(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_52eeba28de) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f1eedc32ee0dc8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4b5a300b179b20():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_45a5a8abe4._empty_0

def _copy_4b5a300b179b20(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_45a5a8abe4(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_45a5a8abe4(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4b5a300b179b20(value, operands):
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

def _store_4b5a300b179b20(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_45a5a8abe4) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_4b5a300b179b20(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_eb2d80a65e055b():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f87211075._empty_0

def _copy_eb2d80a65e055b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f87211075(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f87211075(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_eb2d80a65e055b(value, operands):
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

def _store_eb2d80a65e055b(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f87211075) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_eb2d80a65e055b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5345e17b22ffdc():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5266bf625d._empty_0

def _copy_5345e17b22ffdc(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5266bf625d(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5266bf625d(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5345e17b22ffdc(value, operands):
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

def _store_5345e17b22ffdc(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_5266bf625d) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_5345e17b22ffdc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_152388f588502a():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_fa8741c65b._empty_0

def _copy_152388f588502a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_fa8741c65b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_fa8741c65b(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_152388f588502a(value, operands):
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

def _store_152388f588502a(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_fa8741c65b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_152388f588502a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d82e51ac644201():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f80d34284._empty_0

def _copy_d82e51ac644201(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f80d34284(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f80d34284(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d82e51ac644201(value, operands):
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

def _store_d82e51ac644201(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_7f80d34284) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d82e51ac644201(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b76c1ab353226e():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_87770f18f3._empty_0

def _copy_b76c1ab353226e(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_87770f18f3(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_87770f18f3(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b76c1ab353226e(value, operands):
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

def _store_b76c1ab353226e(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_87770f18f3) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_b76c1ab353226e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c2b805337a15ef():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_cc4519ea55._empty_0

def _copy_c2b805337a15ef(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_cc4519ea55(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_cc4519ea55(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c2b805337a15ef(value, operands):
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

def _store_c2b805337a15ef(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_cc4519ea55) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_c2b805337a15ef(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fa0d6e61ec0cb2():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4abd082b54._empty_0

def _copy_fa0d6e61ec0cb2(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4abd082b54(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4abd082b54(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fa0d6e61ec0cb2(value, operands):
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

def _store_fa0d6e61ec0cb2(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4abd082b54) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_fa0d6e61ec0cb2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e90664a7a09449():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0203df4779._empty_0

def _copy_e90664a7a09449(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0203df4779(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0203df4779(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e90664a7a09449(value, operands):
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

def _store_e90664a7a09449(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0203df4779) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_e90664a7a09449(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7b857e62aa041a():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9f03588ee1._empty_0

def _copy_7b857e62aa041a(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9f03588ee1(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9f03588ee1(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7b857e62aa041a(value, operands):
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

def _store_7b857e62aa041a(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_9f03588ee1) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_7b857e62aa041a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_56212760ea4811():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1457bd05e3._empty_0

def _copy_56212760ea4811(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1457bd05e3(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1457bd05e3(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_56212760ea4811(value, operands):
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

def _store_56212760ea4811(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_1457bd05e3) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_56212760ea4811(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_de73abe17d32e4():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4d744e8d87._empty_0

def _copy_de73abe17d32e4(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4d744e8d87(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4d744e8d87(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_de73abe17d32e4(value, operands):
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

def _store_de73abe17d32e4(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4d744e8d87) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_de73abe17d32e4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f9c8472ac7f5b9():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_54c63fe8b6._empty_0

def _copy_f9c8472ac7f5b9(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_54c63fe8b6(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_54c63fe8b6(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f9c8472ac7f5b9(value, operands):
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

def _store_f9c8472ac7f5b9(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_54c63fe8b6) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f9c8472ac7f5b9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d46d67512ec96b():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4a35ab0247._empty_0

def _copy_d46d67512ec96b(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4a35ab0247(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4a35ab0247(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d46d67512ec96b(value, operands):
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

def _store_d46d67512ec96b(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_4a35ab0247) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d46d67512ec96b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6d7b44dffe9c5d():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0ebc667abe._empty_0

def _copy_6d7b44dffe9c5d(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0ebc667abe(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0ebc667abe(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6d7b44dffe9c5d(value, operands):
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

def _store_6d7b44dffe9c5d(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_0ebc667abe) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6d7b44dffe9c5d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_62ab758a2c94cd():
    return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_95131bd8da._empty_0

def _copy_62ab758a2c94cd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 1:
            raise RuntimeError('invalid enumeration tag')
        snapshot = value._snapshot()
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_95131bd8da(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_95131bd8da(0, [])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_62ab758a2c94cd(value, operands):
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

def _store_62ab758a2c94cd(previous, value):
    if not isinstance(previous, unit_86c4d471a373.Type____tagcompiler_target_npm_catalog_eviden_95131bd8da) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_62ab758a2c94cd(left, right):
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

def _zero_53f6126df9a147():
    return None

def _copy_53f6126df9a147(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_53f6126df9a147(previous, value):
    return value

def _equal_53f6126df9a147(left, right):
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
