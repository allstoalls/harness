from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb import types as unit_6619a2e7c76d
from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638 import types as unit_7c31b37bd0b6
from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564 import types as unit_cffcc7664ef6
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

def _zero_52bf9714699af0():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_b6f27fb68f._empty_0

def _copy_52bf9714699af0(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_52bf9714699af0(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_52bf9714699af0(previous, value):
    return value

def _equal_52bf9714699af0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2a6b66631e0542():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_38de4e2e88._empty_0

def _copy_2a6b66631e0542(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2a6b66631e0542(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_2a6b66631e0542(previous, value):
    return value

def _equal_2a6b66631e0542(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5584a69359b317():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_7f3e68e460._empty_0

def _copy_5584a69359b317(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5584a69359b317(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5584a69359b317(previous, value):
    return value

def _equal_5584a69359b317(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_db8bbf4156004d():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_4e9bfa00b9._empty_0

def _copy_db8bbf4156004d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_db8bbf4156004d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_db8bbf4156004d(previous, value):
    return value

def _equal_db8bbf4156004d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c9d89108796a2e():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_9de351c425._empty_0

def _copy_c9d89108796a2e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c9d89108796a2e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c9d89108796a2e(previous, value):
    return value

def _equal_c9d89108796a2e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e80302bb482803():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_a2bc98a290._empty_0

def _copy_e80302bb482803(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e80302bb482803(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e80302bb482803(previous, value):
    return value

def _equal_e80302bb482803(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bd24f65e1fff91():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_2c832d244f._empty_0

def _copy_bd24f65e1fff91(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bd24f65e1fff91(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_bd24f65e1fff91(previous, value):
    return value

def _equal_bd24f65e1fff91(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_61fde2a4dc9947():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_f60c472ce5._empty_0

def _copy_61fde2a4dc9947(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_61fde2a4dc9947(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_61fde2a4dc9947(previous, value):
    return value

def _equal_61fde2a4dc9947(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8fb1dc8a186b10():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_af5708a50e._empty_0

def _copy_8fb1dc8a186b10(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8fb1dc8a186b10(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8fb1dc8a186b10(previous, value):
    return value

def _equal_8fb1dc8a186b10(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a64f3e13353596():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_f1b1f9e425._empty_0

def _copy_a64f3e13353596(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a64f3e13353596(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a64f3e13353596(previous, value):
    return value

def _equal_a64f3e13353596(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5cf7082072aa16():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_608353ca18._empty_0

def _copy_5cf7082072aa16(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5cf7082072aa16(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5cf7082072aa16(previous, value):
    return value

def _equal_5cf7082072aa16(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_492e51698b1b2d():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_8ae7916463._empty_0

def _copy_492e51698b1b2d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_492e51698b1b2d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_492e51698b1b2d(previous, value):
    return value

def _equal_492e51698b1b2d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4b6528bafa7ca8():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_2f40a70411._empty_0

def _copy_4b6528bafa7ca8(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4b6528bafa7ca8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4b6528bafa7ca8(previous, value):
    return value

def _equal_4b6528bafa7ca8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_11c9c2c3d6f465():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_281f6a38b8._empty_0

def _copy_11c9c2c3d6f465(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_11c9c2c3d6f465(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_11c9c2c3d6f465(previous, value):
    return value

def _equal_11c9c2c3d6f465(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2813d926e86783():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_913b320e46._empty_0

def _copy_2813d926e86783(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2813d926e86783(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_2813d926e86783(previous, value):
    return value

def _equal_2813d926e86783(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5181ae87cfb20f():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_5214cb6f57._empty_0

def _copy_5181ae87cfb20f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5181ae87cfb20f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5181ae87cfb20f(previous, value):
    return value

def _equal_5181ae87cfb20f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f248122b4ac894():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_7eb19b80a3._empty_0

def _copy_f248122b4ac894(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f248122b4ac894(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f248122b4ac894(previous, value):
    return value

def _equal_f248122b4ac894(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0f13a7e0466fa5():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_8eb461731a._empty_0

def _copy_0f13a7e0466fa5(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0f13a7e0466fa5(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0f13a7e0466fa5(previous, value):
    return value

def _equal_0f13a7e0466fa5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_45da0720fe21cd():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_753c2b990a._empty_0

def _copy_45da0720fe21cd(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_45da0720fe21cd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_45da0720fe21cd(previous, value):
    return value

def _equal_45da0720fe21cd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c2c8183aa520ab():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_c4f6446665._empty_0

def _copy_c2c8183aa520ab(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c2c8183aa520ab(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c2c8183aa520ab(previous, value):
    return value

def _equal_c2c8183aa520ab(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_02983f8e21cf18():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_41252cb910._empty_0

def _copy_02983f8e21cf18(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_02983f8e21cf18(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_02983f8e21cf18(previous, value):
    return value

def _equal_02983f8e21cf18(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ca0fc19a489c80():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_8484880e22._empty_0

def _copy_ca0fc19a489c80(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ca0fc19a489c80(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ca0fc19a489c80(previous, value):
    return value

def _equal_ca0fc19a489c80(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_23f45b5ab21271():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_154b27ff3a._empty_0

def _copy_23f45b5ab21271(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_23f45b5ab21271(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_23f45b5ab21271(previous, value):
    return value

def _equal_23f45b5ab21271(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_af90ab9daed082():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_36f329c84f._empty_0

def _copy_af90ab9daed082(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_af90ab9daed082(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_af90ab9daed082(previous, value):
    return value

def _equal_af90ab9daed082(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e7b2092aeaccb9():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_9f97b00916._empty_0

def _copy_e7b2092aeaccb9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e7b2092aeaccb9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e7b2092aeaccb9(previous, value):
    return value

def _equal_e7b2092aeaccb9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_137d7c4dbae9d2():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_de170c80a7._empty_0

def _copy_137d7c4dbae9d2(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_137d7c4dbae9d2(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_137d7c4dbae9d2(previous, value):
    return value

def _equal_137d7c4dbae9d2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_224e51d1e999df():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_11bb0f1d7d._empty_0

def _copy_224e51d1e999df(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_224e51d1e999df(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_224e51d1e999df(previous, value):
    return value

def _equal_224e51d1e999df(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0d2747003b7e6a():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_5c8687992e._empty_0

def _copy_0d2747003b7e6a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0d2747003b7e6a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0d2747003b7e6a(previous, value):
    return value

def _equal_0d2747003b7e6a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_41a41251285d01():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_169a97da3e._empty_0

def _copy_41a41251285d01(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_41a41251285d01(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_41a41251285d01(previous, value):
    return value

def _equal_41a41251285d01(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f9aacbc1c161de():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_399fbdaa29._empty_0

def _copy_f9aacbc1c161de(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f9aacbc1c161de(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f9aacbc1c161de(previous, value):
    return value

def _equal_f9aacbc1c161de(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1c1199b59e888e():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_7f422a20a5._empty_0

def _copy_1c1199b59e888e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1c1199b59e888e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1c1199b59e888e(previous, value):
    return value

def _equal_1c1199b59e888e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9f2c5a67f67177():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_561e469540._empty_0

def _copy_9f2c5a67f67177(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9f2c5a67f67177(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9f2c5a67f67177(previous, value):
    return value

def _equal_9f2c5a67f67177(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9db0aae3b48c8b():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_8ceb8fe436._empty_0

def _copy_9db0aae3b48c8b(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9db0aae3b48c8b(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9db0aae3b48c8b(previous, value):
    return value

def _equal_9db0aae3b48c8b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4803db622f24c8():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_19dfb3b834._empty_0

def _copy_4803db622f24c8(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4803db622f24c8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4803db622f24c8(previous, value):
    return value

def _equal_4803db622f24c8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_eb8f6d8af36d17():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_62e5a13008._empty_0

def _copy_eb8f6d8af36d17(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_eb8f6d8af36d17(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_eb8f6d8af36d17(previous, value):
    return value

def _equal_eb8f6d8af36d17(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_660e55ec2ac280():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_3f9574dde3._empty_0

def _copy_660e55ec2ac280(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_660e55ec2ac280(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_660e55ec2ac280(previous, value):
    return value

def _equal_660e55ec2ac280(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d77592785d8905():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_51a3c801f9._empty_0

def _copy_d77592785d8905(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d77592785d8905(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d77592785d8905(previous, value):
    return value

def _equal_d77592785d8905(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_12c5b33acc7d75():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_0edf2e7bd7._empty_0

def _copy_12c5b33acc7d75(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_12c5b33acc7d75(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_12c5b33acc7d75(previous, value):
    return value

def _equal_12c5b33acc7d75(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b1adb1c14371fe():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_68b0a81c89._empty_0

def _copy_b1adb1c14371fe(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b1adb1c14371fe(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b1adb1c14371fe(previous, value):
    return value

def _equal_b1adb1c14371fe(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f11b8e3cc5e2b5():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_bd9bdc6a17._empty_0

def _copy_f11b8e3cc5e2b5(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f11b8e3cc5e2b5(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f11b8e3cc5e2b5(previous, value):
    return value

def _equal_f11b8e3cc5e2b5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b80e3fb4eea365():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_efd7483e32._empty_0

def _copy_b80e3fb4eea365(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b80e3fb4eea365(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b80e3fb4eea365(previous, value):
    return value

def _equal_b80e3fb4eea365(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1e54fe79f66f79():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_50c60faad0._empty_0

def _copy_1e54fe79f66f79(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1e54fe79f66f79(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1e54fe79f66f79(previous, value):
    return value

def _equal_1e54fe79f66f79(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_59598770dba368():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_4ecf8d20f4._empty_0

def _copy_59598770dba368(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_59598770dba368(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_59598770dba368(previous, value):
    return value

def _equal_59598770dba368(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_70fabf45be3600():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_adda7b6e0d._empty_0

def _copy_70fabf45be3600(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_70fabf45be3600(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_70fabf45be3600(previous, value):
    return value

def _equal_70fabf45be3600(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1a81604ce14b12():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_3f586e1553._empty_0

def _copy_1a81604ce14b12(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1a81604ce14b12(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1a81604ce14b12(previous, value):
    return value

def _equal_1a81604ce14b12(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_231ebe79608438():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_e5ec609981._empty_0

def _copy_231ebe79608438(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_231ebe79608438(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_231ebe79608438(previous, value):
    return value

def _equal_231ebe79608438(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_03c94d60756669():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_977bf5c949._empty_0

def _copy_03c94d60756669(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_03c94d60756669(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_03c94d60756669(previous, value):
    return value

def _equal_03c94d60756669(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d43aa1edbdc121():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_7e5f027e44._empty_0

def _copy_d43aa1edbdc121(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d43aa1edbdc121(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d43aa1edbdc121(previous, value):
    return value

def _equal_d43aa1edbdc121(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_21545636b115b4():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_04f15be800._empty_0

def _copy_21545636b115b4(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_21545636b115b4(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_21545636b115b4(previous, value):
    return value

def _equal_21545636b115b4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4a269ba8f8973c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_81c647ebaa._empty_0

def _copy_4a269ba8f8973c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4a269ba8f8973c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4a269ba8f8973c(previous, value):
    return value

def _equal_4a269ba8f8973c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8b6aae81610be7():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_1291be533c._empty_0

def _copy_8b6aae81610be7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8b6aae81610be7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8b6aae81610be7(previous, value):
    return value

def _equal_8b6aae81610be7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0ee8d9c2ba5240():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_7e677b9e9f._empty_0

def _copy_0ee8d9c2ba5240(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0ee8d9c2ba5240(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0ee8d9c2ba5240(previous, value):
    return value

def _equal_0ee8d9c2ba5240(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_81e5502c83eb23():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_71cdfc2d8c._empty_0

def _copy_81e5502c83eb23(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_81e5502c83eb23(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_81e5502c83eb23(previous, value):
    return value

def _equal_81e5502c83eb23(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e4a243ae0cd351():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_145ea2e46c._empty_0

def _copy_e4a243ae0cd351(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e4a243ae0cd351(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e4a243ae0cd351(previous, value):
    return value

def _equal_e4a243ae0cd351(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ff6f1def709b4d():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_0f64002077._empty_0

def _copy_ff6f1def709b4d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ff6f1def709b4d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ff6f1def709b4d(previous, value):
    return value

def _equal_ff6f1def709b4d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e8e0c18a712a65():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_con_01460379b9._empty_0

def _copy_e8e0c18a712a65(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e8e0c18a712a65(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e8e0c18a712a65(previous, value):
    return value

def _equal_e8e0c18a712a65(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7fbb7e3666b241():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_5209c7d463._empty_0

def _copy_7fbb7e3666b241(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7fbb7e3666b241(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7fbb7e3666b241(previous, value):
    return value

def _equal_7fbb7e3666b241(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a5677563be870c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_8cfa39f018._empty_0

def _copy_a5677563be870c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a5677563be870c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a5677563be870c(previous, value):
    return value

def _equal_a5677563be870c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_978983d1021751():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_6bdcea14e4._empty_0

def _copy_978983d1021751(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_978983d1021751(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_978983d1021751(previous, value):
    return value

def _equal_978983d1021751(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_84c9780f1bae2a():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_ccf0fd242d._empty_0

def _copy_84c9780f1bae2a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_84c9780f1bae2a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_84c9780f1bae2a(previous, value):
    return value

def _equal_84c9780f1bae2a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d3e28ab8ea56ca():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_5310dfdbe5._empty_0

def _copy_d3e28ab8ea56ca(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d3e28ab8ea56ca(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d3e28ab8ea56ca(previous, value):
    return value

def _equal_d3e28ab8ea56ca(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3a5d0ad26d5343():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_d35c8a5ecb._empty_0

def _copy_3a5d0ad26d5343(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3a5d0ad26d5343(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3a5d0ad26d5343(previous, value):
    return value

def _equal_3a5d0ad26d5343(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f77ac567f7619e():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_ce2c835cfa._empty_0

def _copy_f77ac567f7619e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f77ac567f7619e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f77ac567f7619e(previous, value):
    return value

def _equal_f77ac567f7619e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7c301afe14cf36():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_b73e42aa4d._empty_0

def _copy_7c301afe14cf36(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7c301afe14cf36(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7c301afe14cf36(previous, value):
    return value

def _equal_7c301afe14cf36(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7807fe8edb5559():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_a03032132f._empty_0

def _copy_7807fe8edb5559(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7807fe8edb5559(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7807fe8edb5559(previous, value):
    return value

def _equal_7807fe8edb5559(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6755c68e01414c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_353cabc65b._empty_0

def _copy_6755c68e01414c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6755c68e01414c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6755c68e01414c(previous, value):
    return value

def _equal_6755c68e01414c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_990d19d0f0debd():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_786290bb88._empty_0

def _copy_990d19d0f0debd(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_990d19d0f0debd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_990d19d0f0debd(previous, value):
    return value

def _equal_990d19d0f0debd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d6991acec1b4e8():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_e1e89ffda1._empty_0

def _copy_d6991acec1b4e8(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d6991acec1b4e8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d6991acec1b4e8(previous, value):
    return value

def _equal_d6991acec1b4e8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d09374c212e82c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_9f5ed6dcea._empty_0

def _copy_d09374c212e82c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d09374c212e82c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d09374c212e82c(previous, value):
    return value

def _equal_d09374c212e82c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_90a03f9459aa63():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_72dae76f9c._empty_0

def _copy_90a03f9459aa63(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_90a03f9459aa63(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_90a03f9459aa63(previous, value):
    return value

def _equal_90a03f9459aa63(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d2e8b741a60bd4():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_39fa336a7b._empty_0

def _copy_d2e8b741a60bd4(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d2e8b741a60bd4(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d2e8b741a60bd4(previous, value):
    return value

def _equal_d2e8b741a60bd4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9b9d5f8e5c8b3e():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_f3c59f0438._empty_0

def _copy_9b9d5f8e5c8b3e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9b9d5f8e5c8b3e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9b9d5f8e5c8b3e(previous, value):
    return value

def _equal_9b9d5f8e5c8b3e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3ad95e86f39859():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_91147a7b28._empty_0

def _copy_3ad95e86f39859(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3ad95e86f39859(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3ad95e86f39859(previous, value):
    return value

def _equal_3ad95e86f39859(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_91a1a08af57f38():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_ec67faee30._empty_0

def _copy_91a1a08af57f38(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_91a1a08af57f38(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_91a1a08af57f38(previous, value):
    return value

def _equal_91a1a08af57f38(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b4393161b458f1():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_751ec984d4._empty_0

def _copy_b4393161b458f1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b4393161b458f1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b4393161b458f1(previous, value):
    return value

def _equal_b4393161b458f1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_173321e4e8eeef():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_18b13eadab._empty_0

def _copy_173321e4e8eeef(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_173321e4e8eeef(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_173321e4e8eeef(previous, value):
    return value

def _equal_173321e4e8eeef(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_05af46ee9d1647():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_04cd088fba._empty_0

def _copy_05af46ee9d1647(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_05af46ee9d1647(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_05af46ee9d1647(previous, value):
    return value

def _equal_05af46ee9d1647(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3f7b9ee9102802():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_7597fbfd16._empty_0

def _copy_3f7b9ee9102802(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3f7b9ee9102802(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3f7b9ee9102802(previous, value):
    return value

def _equal_3f7b9ee9102802(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_84f79ac643ee39():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_24f4d2a3ad._empty_0

def _copy_84f79ac643ee39(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_84f79ac643ee39(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_84f79ac643ee39(previous, value):
    return value

def _equal_84f79ac643ee39(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9de8df3f1a9d76():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_c40def3ac3._empty_0

def _copy_9de8df3f1a9d76(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9de8df3f1a9d76(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9de8df3f1a9d76(previous, value):
    return value

def _equal_9de8df3f1a9d76(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d82087cfbebb29():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_50348eb72b._empty_0

def _copy_d82087cfbebb29(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d82087cfbebb29(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d82087cfbebb29(previous, value):
    return value

def _equal_d82087cfbebb29(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fbea3444487f42():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_b0cafa9271._empty_0

def _copy_fbea3444487f42(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fbea3444487f42(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_fbea3444487f42(previous, value):
    return value

def _equal_fbea3444487f42(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e84a5029d2d61a():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_8ac74ba38f._empty_0

def _copy_e84a5029d2d61a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e84a5029d2d61a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e84a5029d2d61a(previous, value):
    return value

def _equal_e84a5029d2d61a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a958b1d3378109():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_95d4fc4123._empty_0

def _copy_a958b1d3378109(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a958b1d3378109(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a958b1d3378109(previous, value):
    return value

def _equal_a958b1d3378109(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_838d6010d4df45():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_7274815d12._empty_0

def _copy_838d6010d4df45(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_838d6010d4df45(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_838d6010d4df45(previous, value):
    return value

def _equal_838d6010d4df45(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6677acd38c9749():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_ca0d08041f._empty_0

def _copy_6677acd38c9749(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6677acd38c9749(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6677acd38c9749(previous, value):
    return value

def _equal_6677acd38c9749(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3eca571b80d224():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_25f18fef16._empty_0

def _copy_3eca571b80d224(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3eca571b80d224(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3eca571b80d224(previous, value):
    return value

def _equal_3eca571b80d224(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b83040261aaa00():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_55050220a6._empty_0

def _copy_b83040261aaa00(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b83040261aaa00(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b83040261aaa00(previous, value):
    return value

def _equal_b83040261aaa00(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fb61a1c9d4e102():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_1ccac4d516._empty_0

def _copy_fb61a1c9d4e102(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fb61a1c9d4e102(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_fb61a1c9d4e102(previous, value):
    return value

def _equal_fb61a1c9d4e102(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f4685729b624fe():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_24263ad60b._empty_0

def _copy_f4685729b624fe(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f4685729b624fe(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f4685729b624fe(previous, value):
    return value

def _equal_f4685729b624fe(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c51faf0c330302():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_6e8526b126._empty_0

def _copy_c51faf0c330302(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c51faf0c330302(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c51faf0c330302(previous, value):
    return value

def _equal_c51faf0c330302(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_59074cb83ddedd():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_5f8d9fe5ea._empty_0

def _copy_59074cb83ddedd(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_59074cb83ddedd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_59074cb83ddedd(previous, value):
    return value

def _equal_59074cb83ddedd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6f29b70d3e4ccb():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_d5e3e87480._empty_0

def _copy_6f29b70d3e4ccb(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6f29b70d3e4ccb(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6f29b70d3e4ccb(previous, value):
    return value

def _equal_6f29b70d3e4ccb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4baca9af632477():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_7d9fec5d30._empty_0

def _copy_4baca9af632477(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4baca9af632477(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4baca9af632477(previous, value):
    return value

def _equal_4baca9af632477(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b20543999fb027():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_85ace9117a._empty_0

def _copy_b20543999fb027(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b20543999fb027(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b20543999fb027(previous, value):
    return value

def _equal_b20543999fb027(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0d035f171fde01():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_80c513ebdd._empty_0

def _copy_0d035f171fde01(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0d035f171fde01(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0d035f171fde01(previous, value):
    return value

def _equal_0d035f171fde01(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_243df727ecdb72():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_ca06acc7e4._empty_0

def _copy_243df727ecdb72(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_243df727ecdb72(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_243df727ecdb72(previous, value):
    return value

def _equal_243df727ecdb72(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0375e3063c53f1():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_b7f580901a._empty_0

def _copy_0375e3063c53f1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0375e3063c53f1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0375e3063c53f1(previous, value):
    return value

def _equal_0375e3063c53f1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_06ef7da570b20c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_01db7eeb7a._empty_0

def _copy_06ef7da570b20c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_06ef7da570b20c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_06ef7da570b20c(previous, value):
    return value

def _equal_06ef7da570b20c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4452127cb9d056():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_21ef733020._empty_0

def _copy_4452127cb9d056(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4452127cb9d056(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4452127cb9d056(previous, value):
    return value

def _equal_4452127cb9d056(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dc0d0c5a83002d():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_e6b89d7dd8._empty_0

def _copy_dc0d0c5a83002d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dc0d0c5a83002d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_dc0d0c5a83002d(previous, value):
    return value

def _equal_dc0d0c5a83002d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_98730160d5f508():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_30af611d5c._empty_0

def _copy_98730160d5f508(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_98730160d5f508(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_98730160d5f508(previous, value):
    return value

def _equal_98730160d5f508(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_68b3d314614635():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_be1842db5d._empty_0

def _copy_68b3d314614635(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_68b3d314614635(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_68b3d314614635(previous, value):
    return value

def _equal_68b3d314614635(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7d2c5dd0442897():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_76863924c3._empty_0

def _copy_7d2c5dd0442897(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7d2c5dd0442897(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7d2c5dd0442897(previous, value):
    return value

def _equal_7d2c5dd0442897(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b10e2c7ea27aca():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_046d1c2a6d._empty_0

def _copy_b10e2c7ea27aca(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b10e2c7ea27aca(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b10e2c7ea27aca(previous, value):
    return value

def _equal_b10e2c7ea27aca(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_69c0a1ffb96e52():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_8855d2abca._empty_0

def _copy_69c0a1ffb96e52(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_69c0a1ffb96e52(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_69c0a1ffb96e52(previous, value):
    return value

def _equal_69c0a1ffb96e52(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4cf9a5ff2fc1f3():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_46fc949d79._empty_0

def _copy_4cf9a5ff2fc1f3(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4cf9a5ff2fc1f3(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4cf9a5ff2fc1f3(previous, value):
    return value

def _equal_4cf9a5ff2fc1f3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_54492476c61bfe():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_76297a4618._empty_0

def _copy_54492476c61bfe(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_54492476c61bfe(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_54492476c61bfe(previous, value):
    return value

def _equal_54492476c61bfe(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b9f3c4719b59bc():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_cd2670ee5d._empty_0

def _copy_b9f3c4719b59bc(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b9f3c4719b59bc(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b9f3c4719b59bc(previous, value):
    return value

def _equal_b9f3c4719b59bc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_51ed439ffccba9():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_3b1c5c99fc._empty_0

def _copy_51ed439ffccba9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_51ed439ffccba9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_51ed439ffccba9(previous, value):
    return value

def _equal_51ed439ffccba9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e903fd9b397da6():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_41d77fff01._empty_0

def _copy_e903fd9b397da6(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e903fd9b397da6(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e903fd9b397da6(previous, value):
    return value

def _equal_e903fd9b397da6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a5231f38534b39():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_53c6dd1eff._empty_0

def _copy_a5231f38534b39(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a5231f38534b39(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a5231f38534b39(previous, value):
    return value

def _equal_a5231f38534b39(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_93c16be15d5800():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_93e2b214d2._empty_0

def _copy_93c16be15d5800(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_93c16be15d5800(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_93c16be15d5800(previous, value):
    return value

def _equal_93c16be15d5800(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6790184c2f5575():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_296ee24c6a._empty_0

def _copy_6790184c2f5575(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6790184c2f5575(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6790184c2f5575(previous, value):
    return value

def _equal_6790184c2f5575(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_eabfcda1f45c07():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_ff0753a8c9._empty_0

def _copy_eabfcda1f45c07(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_eabfcda1f45c07(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_eabfcda1f45c07(previous, value):
    return value

def _equal_eabfcda1f45c07(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d8212f011313be():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_b8f72bb377._empty_0

def _copy_d8212f011313be(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d8212f011313be(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d8212f011313be(previous, value):
    return value

def _equal_d8212f011313be(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_27816d3d5189dd():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_d79276591c._empty_0

def _copy_27816d3d5189dd(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_27816d3d5189dd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_27816d3d5189dd(previous, value):
    return value

def _equal_27816d3d5189dd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d113d1d3ef67a9():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_6e2ba2f3e7._empty_0

def _copy_d113d1d3ef67a9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d113d1d3ef67a9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d113d1d3ef67a9(previous, value):
    return value

def _equal_d113d1d3ef67a9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8b4a19fda67c34():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_6fc98e007b._empty_0

def _copy_8b4a19fda67c34(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8b4a19fda67c34(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8b4a19fda67c34(previous, value):
    return value

def _equal_8b4a19fda67c34(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_545196292ee1cf():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_e128a38759._empty_0

def _copy_545196292ee1cf(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_545196292ee1cf(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_545196292ee1cf(previous, value):
    return value

def _equal_545196292ee1cf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8aa34a0601c4c7():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_a8e3a886b9._empty_0

def _copy_8aa34a0601c4c7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8aa34a0601c4c7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8aa34a0601c4c7(previous, value):
    return value

def _equal_8aa34a0601c4c7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_225dc60743dbc7():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_1f4286ad69._empty_0

def _copy_225dc60743dbc7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_225dc60743dbc7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_225dc60743dbc7(previous, value):
    return value

def _equal_225dc60743dbc7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b89369e0983ef8():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_43c72ceac3._empty_0

def _copy_b89369e0983ef8(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b89369e0983ef8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b89369e0983ef8(previous, value):
    return value

def _equal_b89369e0983ef8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5fadfd1db1e5bc():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_213dcdbb4c._empty_0

def _copy_5fadfd1db1e5bc(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5fadfd1db1e5bc(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5fadfd1db1e5bc(previous, value):
    return value

def _equal_5fadfd1db1e5bc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_078557f61b7dc5():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_5103177c1c._empty_0

def _copy_078557f61b7dc5(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_078557f61b7dc5(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_078557f61b7dc5(previous, value):
    return value

def _equal_078557f61b7dc5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bf1022f8d38df1():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_baa98f660d._empty_0

def _copy_bf1022f8d38df1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bf1022f8d38df1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_bf1022f8d38df1(previous, value):
    return value

def _equal_bf1022f8d38df1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_60d9d65e0732dd():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_85b3637ac9._empty_0

def _copy_60d9d65e0732dd(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_60d9d65e0732dd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_60d9d65e0732dd(previous, value):
    return value

def _equal_60d9d65e0732dd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5bcd5ba1286d7e():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_1d5914cbc8._empty_0

def _copy_5bcd5ba1286d7e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5bcd5ba1286d7e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5bcd5ba1286d7e(previous, value):
    return value

def _equal_5bcd5ba1286d7e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_36b8158ffac205():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_01c1b6113d._empty_0

def _copy_36b8158ffac205(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_36b8158ffac205(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_36b8158ffac205(previous, value):
    return value

def _equal_36b8158ffac205(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1585afd3ca893f():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_2e84c11087._empty_0

def _copy_1585afd3ca893f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1585afd3ca893f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1585afd3ca893f(previous, value):
    return value

def _equal_1585afd3ca893f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d5efe2e477e89b():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_00947f8038._empty_0

def _copy_d5efe2e477e89b(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d5efe2e477e89b(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d5efe2e477e89b(previous, value):
    return value

def _equal_d5efe2e477e89b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6bc599af017f6e():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_93ed2c8174._empty_0

def _copy_6bc599af017f6e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6bc599af017f6e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6bc599af017f6e(previous, value):
    return value

def _equal_6bc599af017f6e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ff2d5b4cdada2c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_16abe5c319._empty_0

def _copy_ff2d5b4cdada2c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ff2d5b4cdada2c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ff2d5b4cdada2c(previous, value):
    return value

def _equal_ff2d5b4cdada2c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8dbf7db240d221():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_6bf0ef037e._empty_0

def _copy_8dbf7db240d221(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8dbf7db240d221(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8dbf7db240d221(previous, value):
    return value

def _equal_8dbf7db240d221(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9cffac455034f9():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_dd0bc6cf95._empty_0

def _copy_9cffac455034f9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9cffac455034f9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9cffac455034f9(previous, value):
    return value

def _equal_9cffac455034f9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8d71ab561727f3():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_bbb7fd4160._empty_0

def _copy_8d71ab561727f3(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8d71ab561727f3(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8d71ab561727f3(previous, value):
    return value

def _equal_8d71ab561727f3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e9a4ef29ded19e():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_88267c3875._empty_0

def _copy_e9a4ef29ded19e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e9a4ef29ded19e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e9a4ef29ded19e(previous, value):
    return value

def _equal_e9a4ef29ded19e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dbdd3c85cf0a78():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_950f830945._empty_0

def _copy_dbdd3c85cf0a78(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dbdd3c85cf0a78(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_dbdd3c85cf0a78(previous, value):
    return value

def _equal_dbdd3c85cf0a78(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1eba385a045fdf():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_9f65d944f1._empty_0

def _copy_1eba385a045fdf(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1eba385a045fdf(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1eba385a045fdf(previous, value):
    return value

def _equal_1eba385a045fdf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0c382aee642db3():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_b3d6b664e7._empty_0

def _copy_0c382aee642db3(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0c382aee642db3(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0c382aee642db3(previous, value):
    return value

def _equal_0c382aee642db3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_92e37c0a4ac228():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_ae4af6e50d._empty_0

def _copy_92e37c0a4ac228(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_92e37c0a4ac228(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_92e37c0a4ac228(previous, value):
    return value

def _equal_92e37c0a4ac228(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a5cc0c948a9c13():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_7c8c27f8c4._empty_0

def _copy_a5cc0c948a9c13(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a5cc0c948a9c13(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a5cc0c948a9c13(previous, value):
    return value

def _equal_a5cc0c948a9c13(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a528a9906d8e7c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_9b1f215243._empty_0

def _copy_a528a9906d8e7c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a528a9906d8e7c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a528a9906d8e7c(previous, value):
    return value

def _equal_a528a9906d8e7c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2eeee5aa77dc02():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_2335cf589e._empty_0

def _copy_2eeee5aa77dc02(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2eeee5aa77dc02(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_2eeee5aa77dc02(previous, value):
    return value

def _equal_2eeee5aa77dc02(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_393e5d68567f92():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_423ffa1bf7._empty_0

def _copy_393e5d68567f92(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_393e5d68567f92(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_393e5d68567f92(previous, value):
    return value

def _equal_393e5d68567f92(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b66a9222f7b068():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_0a870f6b80._empty_0

def _copy_b66a9222f7b068(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b66a9222f7b068(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b66a9222f7b068(previous, value):
    return value

def _equal_b66a9222f7b068(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fe026b7756235d():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_7149bff69d._empty_0

def _copy_fe026b7756235d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fe026b7756235d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_fe026b7756235d(previous, value):
    return value

def _equal_fe026b7756235d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3ecf7d596c163c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_d34e24d789._empty_0

def _copy_3ecf7d596c163c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3ecf7d596c163c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3ecf7d596c163c(previous, value):
    return value

def _equal_3ecf7d596c163c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e07a03d91a888b():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_66264ae84b._empty_0

def _copy_e07a03d91a888b(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e07a03d91a888b(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e07a03d91a888b(previous, value):
    return value

def _equal_e07a03d91a888b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7f0da228da39c7():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_457647627d._empty_0

def _copy_7f0da228da39c7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7f0da228da39c7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7f0da228da39c7(previous, value):
    return value

def _equal_7f0da228da39c7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9ccf444809e404():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_bfe53fa708._empty_0

def _copy_9ccf444809e404(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9ccf444809e404(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9ccf444809e404(previous, value):
    return value

def _equal_9ccf444809e404(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b3eeee5ed72bfc():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_6c89723576._empty_0

def _copy_b3eeee5ed72bfc(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b3eeee5ed72bfc(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b3eeee5ed72bfc(previous, value):
    return value

def _equal_b3eeee5ed72bfc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c7135d7d5be05c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_76230febe7._empty_0

def _copy_c7135d7d5be05c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c7135d7d5be05c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c7135d7d5be05c(previous, value):
    return value

def _equal_c7135d7d5be05c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d6d2d33961a0bc():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_41fd9b68ce._empty_0

def _copy_d6d2d33961a0bc(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d6d2d33961a0bc(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d6d2d33961a0bc(previous, value):
    return value

def _equal_d6d2d33961a0bc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_769f5a0b1d478e():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_30894165c0._empty_0

def _copy_769f5a0b1d478e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_769f5a0b1d478e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_769f5a0b1d478e(previous, value):
    return value

def _equal_769f5a0b1d478e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e605f5171c78a2():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_8333a751e6._empty_0

def _copy_e605f5171c78a2(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e605f5171c78a2(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e605f5171c78a2(previous, value):
    return value

def _equal_e605f5171c78a2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_010ccac9de9813():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_f464b6ace9._empty_0

def _copy_010ccac9de9813(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_010ccac9de9813(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_010ccac9de9813(previous, value):
    return value

def _equal_010ccac9de9813(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_338ef0ad48a2a9():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_6ee9fd0734._empty_0

def _copy_338ef0ad48a2a9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_338ef0ad48a2a9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_338ef0ad48a2a9(previous, value):
    return value

def _equal_338ef0ad48a2a9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_065b7b6ebe6187():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_10b63e8692._empty_0

def _copy_065b7b6ebe6187(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_065b7b6ebe6187(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_065b7b6ebe6187(previous, value):
    return value

def _equal_065b7b6ebe6187(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6b5c4d39afdce1():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_61f68ee577._empty_0

def _copy_6b5c4d39afdce1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6b5c4d39afdce1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6b5c4d39afdce1(previous, value):
    return value

def _equal_6b5c4d39afdce1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bc1b299b0ccace():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_41d91a402f._empty_0

def _copy_bc1b299b0ccace(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bc1b299b0ccace(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_bc1b299b0ccace(previous, value):
    return value

def _equal_bc1b299b0ccace(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8a438c173a4f5e():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_a7a3b5c749._empty_0

def _copy_8a438c173a4f5e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8a438c173a4f5e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8a438c173a4f5e(previous, value):
    return value

def _equal_8a438c173a4f5e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1a7fbfc6110188():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_16e19341b5._empty_0

def _copy_1a7fbfc6110188(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1a7fbfc6110188(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1a7fbfc6110188(previous, value):
    return value

def _equal_1a7fbfc6110188(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ac75ccd88e29ab():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_e83002c4fc._empty_0

def _copy_ac75ccd88e29ab(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ac75ccd88e29ab(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ac75ccd88e29ab(previous, value):
    return value

def _equal_ac75ccd88e29ab(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_faa00a7be60896():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_22fb0ec266._empty_0

def _copy_faa00a7be60896(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_faa00a7be60896(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_faa00a7be60896(previous, value):
    return value

def _equal_faa00a7be60896(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4ce73e13301b0c():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_42e016acbd._empty_0

def _copy_4ce73e13301b0c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4ce73e13301b0c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4ce73e13301b0c(previous, value):
    return value

def _equal_4ce73e13301b0c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3a57e44bb8dcaf():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_499af5f6a9._empty_0

def _copy_3a57e44bb8dcaf(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3a57e44bb8dcaf(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3a57e44bb8dcaf(previous, value):
    return value

def _equal_3a57e44bb8dcaf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dc82296773e4d1():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_797a75aefc._empty_0

def _copy_dc82296773e4d1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dc82296773e4d1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_dc82296773e4d1(previous, value):
    return value

def _equal_dc82296773e4d1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a363fbf2a86ce7():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_002380dd53._empty_0

def _copy_a363fbf2a86ce7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a363fbf2a86ce7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a363fbf2a86ce7(previous, value):
    return value

def _equal_a363fbf2a86ce7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d484d5016ebbe8():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_f46b5e3fab._empty_0

def _copy_d484d5016ebbe8(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d484d5016ebbe8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d484d5016ebbe8(previous, value):
    return value

def _equal_d484d5016ebbe8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_613a97a71f15f1():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_9693c55448._empty_0

def _copy_613a97a71f15f1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_613a97a71f15f1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_613a97a71f15f1(previous, value):
    return value

def _equal_613a97a71f15f1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c75f19318de690():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_57c2502aae._empty_0

def _copy_c75f19318de690(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c75f19318de690(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c75f19318de690(previous, value):
    return value

def _equal_c75f19318de690(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7af74dc6ad8dee():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_04afed59b1._empty_0

def _copy_7af74dc6ad8dee(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7af74dc6ad8dee(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7af74dc6ad8dee(previous, value):
    return value

def _equal_7af74dc6ad8dee(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ad8295e72fa924():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_7c1a9c185b._empty_0

def _copy_ad8295e72fa924(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ad8295e72fa924(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ad8295e72fa924(previous, value):
    return value

def _equal_ad8295e72fa924(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_96cd4778e27a42():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_1e12b97421._empty_0

def _copy_96cd4778e27a42(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_96cd4778e27a42(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_96cd4778e27a42(previous, value):
    return value

def _equal_96cd4778e27a42(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_212d7b8c2104d1():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_569d38a9af._empty_0

def _copy_212d7b8c2104d1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_212d7b8c2104d1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_212d7b8c2104d1(previous, value):
    return value

def _equal_212d7b8c2104d1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bda17048257f98():
    return unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_5700b1997f._empty_0

def _copy_bda17048257f98(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bda17048257f98(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_bda17048257f98(previous, value):
    return value

def _equal_bda17048257f98(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5be2cea38c4e3b():
    return unit_6619a2e7c76d.Type_chunk_react_mjs_t2p_switch_break_3662____35eff4e9f2._empty_0

def _copy_5be2cea38c4e3b(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5be2cea38c4e3b(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5be2cea38c4e3b(previous, value):
    return value

def _equal_5be2cea38c4e3b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_acd1f9b4417856():
    return unit_6619a2e7c76d.Type_chunk_react_mjs_t2p_switch_break_3769____11c90f11ae._empty_0

def _copy_acd1f9b4417856(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_acd1f9b4417856(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_acd1f9b4417856(previous, value):
    return value

def _equal_acd1f9b4417856(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d50a020dd75706():
    return unit_6619a2e7c76d.Type_chunk_react_mjs_t2p_switch_break_4412____497e201168._empty_0

def _copy_d50a020dd75706(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d50a020dd75706(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d50a020dd75706(previous, value):
    return value

def _equal_d50a020dd75706(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_837cd862a89d75():
    return unit_6619a2e7c76d.Type_chunk_react_mjs_t2p_switch_break_4501____a8cc7bc404._empty_0

def _copy_837cd862a89d75(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_837cd862a89d75(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_837cd862a89d75(previous, value):
    return value

def _equal_837cd862a89d75(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9c96e4faedffbc():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_109524___2dee2f2f77._empty_0

def _copy_9c96e4faedffbc(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9c96e4faedffbc(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9c96e4faedffbc(previous, value):
    return value

def _equal_9c96e4faedffbc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_17d6ed5daa67d2():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_110303___1d0e2a2773._empty_0

def _copy_17d6ed5daa67d2(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_17d6ed5daa67d2(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_17d6ed5daa67d2(previous, value):
    return value

def _equal_17d6ed5daa67d2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b45b7021e571be():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_124119___0cb5790677._empty_0

def _copy_b45b7021e571be(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b45b7021e571be(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b45b7021e571be(previous, value):
    return value

def _equal_b45b7021e571be(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e59548c000fcbf():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_138845___810627aaa1._empty_0

def _copy_e59548c000fcbf(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e59548c000fcbf(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e59548c000fcbf(previous, value):
    return value

def _equal_e59548c000fcbf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1a19a2167490eb():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_139622___be2c287883._empty_0

def _copy_1a19a2167490eb(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1a19a2167490eb(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1a19a2167490eb(previous, value):
    return value

def _equal_1a19a2167490eb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0e90356255af66():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_155208___1de0b7d428._empty_0

def _copy_0e90356255af66(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0e90356255af66(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0e90356255af66(previous, value):
    return value

def _equal_0e90356255af66(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ced720e72460c0():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1574352__d5ac502a4f._empty_0

def _copy_ced720e72460c0(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ced720e72460c0(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ced720e72460c0(previous, value):
    return value

def _equal_ced720e72460c0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_419da5b9f34025():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1582945__d4bf459265._empty_0

def _copy_419da5b9f34025(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_419da5b9f34025(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_419da5b9f34025(previous, value):
    return value

def _equal_419da5b9f34025(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_aaaff56f7ce02a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_168344___6c84d93e82._empty_0

def _copy_aaaff56f7ce02a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_aaaff56f7ce02a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_aaaff56f7ce02a(previous, value):
    return value

def _equal_aaaff56f7ce02a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ab073112588ce4():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1686071__87c5eeb577._empty_0

def _copy_ab073112588ce4(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ab073112588ce4(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ab073112588ce4(previous, value):
    return value

def _equal_ab073112588ce4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_020256b2a22e19():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1694664__5c2a9dd7ef._empty_0

def _copy_020256b2a22e19(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_020256b2a22e19(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_020256b2a22e19(previous, value):
    return value

def _equal_020256b2a22e19(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_cf903650edc466():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_172235___4599fd45f0._empty_0

def _copy_cf903650edc466(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_cf903650edc466(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_cf903650edc466(previous, value):
    return value

def _equal_cf903650edc466(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d679ed85ede988():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1731500__8ce04fffa8._empty_0

def _copy_d679ed85ede988(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d679ed85ede988(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d679ed85ede988(previous, value):
    return value

def _equal_d679ed85ede988(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6e51553976690c():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1738962__fe3952d2ec._empty_0

def _copy_6e51553976690c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6e51553976690c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6e51553976690c(previous, value):
    return value

def _equal_6e51553976690c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_578d3f1ef8e1bb():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1792955__d40bf145a0._empty_0

def _copy_578d3f1ef8e1bb(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_578d3f1ef8e1bb(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_578d3f1ef8e1bb(previous, value):
    return value

def _equal_578d3f1ef8e1bb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0ad5fb2f4547c3():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_187217___a54f6edb5c._empty_0

def _copy_0ad5fb2f4547c3(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0ad5fb2f4547c3(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0ad5fb2f4547c3(previous, value):
    return value

def _equal_0ad5fb2f4547c3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4e70f7a1d6f1b0():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2034890__e43733d331._empty_0

def _copy_4e70f7a1d6f1b0(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4e70f7a1d6f1b0(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4e70f7a1d6f1b0(previous, value):
    return value

def _equal_4e70f7a1d6f1b0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_819e05c9aaa461():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_207411___64046b5c01._empty_0

def _copy_819e05c9aaa461(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_819e05c9aaa461(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_819e05c9aaa461(previous, value):
    return value

def _equal_819e05c9aaa461(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7b0b79613f536b():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_211076___479bd3e4a1._empty_0

def _copy_7b0b79613f536b(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7b0b79613f536b(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7b0b79613f536b(previous, value):
    return value

def _equal_7b0b79613f536b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_34b5a339b71578():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2206412__556f916fc9._empty_0

def _copy_34b5a339b71578(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_34b5a339b71578(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_34b5a339b71578(previous, value):
    return value

def _equal_34b5a339b71578(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1d6bdefa801b70():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2267637__8b4ac0bc3d._empty_0

def _copy_1d6bdefa801b70(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1d6bdefa801b70(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1d6bdefa801b70(previous, value):
    return value

def _equal_1d6bdefa801b70(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_da4ed7628ca992():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2335924__b427efe3b8._empty_0

def _copy_da4ed7628ca992(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_da4ed7628ca992(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_da4ed7628ca992(previous, value):
    return value

def _equal_da4ed7628ca992(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_de6e5e216f3140():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2388300__2f152a5d22._empty_0

def _copy_de6e5e216f3140(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_de6e5e216f3140(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_de6e5e216f3140(previous, value):
    return value

def _equal_de6e5e216f3140(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e6e3d2106d230d():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2391716__7b32ba3fe9._empty_0

def _copy_e6e3d2106d230d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e6e3d2106d230d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e6e3d2106d230d(previous, value):
    return value

def _equal_e6e3d2106d230d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_732656140ab794():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2411088__93000a6a37._empty_0

def _copy_732656140ab794(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_732656140ab794(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_732656140ab794(previous, value):
    return value

def _equal_732656140ab794(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_dac26e76c5a343():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2415249__3fc2f1fafd._empty_0

def _copy_dac26e76c5a343(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_dac26e76c5a343(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_dac26e76c5a343(previous, value):
    return value

def _equal_dac26e76c5a343(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9e49af472a6d55():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2424411__ebf05b946f._empty_0

def _copy_9e49af472a6d55(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9e49af472a6d55(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9e49af472a6d55(previous, value):
    return value

def _equal_9e49af472a6d55(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b4246c6d16f318():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2429434__7dca228a39._empty_0

def _copy_b4246c6d16f318(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b4246c6d16f318(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b4246c6d16f318(previous, value):
    return value

def _equal_b4246c6d16f318(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_afe748d5887c45():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2441767__649b110cae._empty_0

def _copy_afe748d5887c45(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_afe748d5887c45(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_afe748d5887c45(previous, value):
    return value

def _equal_afe748d5887c45(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2f91712c091788():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2449549__71a166cfb4._empty_0

def _copy_2f91712c091788(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2f91712c091788(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_2f91712c091788(previous, value):
    return value

def _equal_2f91712c091788(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_034dc979c5e49f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2496234__e409cc4a18._empty_0

def _copy_034dc979c5e49f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_034dc979c5e49f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_034dc979c5e49f(previous, value):
    return value

def _equal_034dc979c5e49f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a9b1df0f19cc5f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_251001___13ccdb81e1._empty_0

def _copy_a9b1df0f19cc5f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a9b1df0f19cc5f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a9b1df0f19cc5f(previous, value):
    return value

def _equal_a9b1df0f19cc5f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d37a7e1b5b54f7():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2550475__3c5b9fe7e3._empty_0

def _copy_d37a7e1b5b54f7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d37a7e1b5b54f7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d37a7e1b5b54f7(previous, value):
    return value

def _equal_d37a7e1b5b54f7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c3f71906ef62a0():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2555396__10724e19f0._empty_0

def _copy_c3f71906ef62a0(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c3f71906ef62a0(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c3f71906ef62a0(previous, value):
    return value

def _equal_c3f71906ef62a0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9b9adcc41c8689():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2583138__4cb686f5ac._empty_0

def _copy_9b9adcc41c8689(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9b9adcc41c8689(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9b9adcc41c8689(previous, value):
    return value

def _equal_9b9adcc41c8689(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_456807240b6c20():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2587961__75dde7c39d._empty_0

def _copy_456807240b6c20(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_456807240b6c20(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_456807240b6c20(previous, value):
    return value

def _equal_456807240b6c20(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_aa660091f60fdd():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_259594___ae41ef5e0c._empty_0

def _copy_aa660091f60fdd(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_aa660091f60fdd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_aa660091f60fdd(previous, value):
    return value

def _equal_aa660091f60fdd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c79523917c3b2a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2596180__c827213094._empty_0

def _copy_c79523917c3b2a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c79523917c3b2a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c79523917c3b2a(previous, value):
    return value

def _equal_c79523917c3b2a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_df3eac4a3d044d():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2598266__e82a540493._empty_0

def _copy_df3eac4a3d044d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_df3eac4a3d044d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_df3eac4a3d044d(previous, value):
    return value

def _equal_df3eac4a3d044d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fbf304a369b4e7():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2726947__072342bc86._empty_0

def _copy_fbf304a369b4e7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fbf304a369b4e7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_fbf304a369b4e7(previous, value):
    return value

def _equal_fbf304a369b4e7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ef698994bc692c():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2730492__8cbac7b45c._empty_0

def _copy_ef698994bc692c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ef698994bc692c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ef698994bc692c(previous, value):
    return value

def _equal_ef698994bc692c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f2bc2a41cbad60():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_27696____8fd280084b._empty_0

def _copy_f2bc2a41cbad60(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f2bc2a41cbad60(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f2bc2a41cbad60(previous, value):
    return value

def _equal_f2bc2a41cbad60(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6832035412c9e6():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2821705__475cf40f98._empty_0

def _copy_6832035412c9e6(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6832035412c9e6(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6832035412c9e6(previous, value):
    return value

def _equal_6832035412c9e6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ff674532bddcc1():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2823412__71f213260d._empty_0

def _copy_ff674532bddcc1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ff674532bddcc1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ff674532bddcc1(previous, value):
    return value

def _equal_ff674532bddcc1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d001b7291e2a88():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2830190__7f35d6d36e._empty_0

def _copy_d001b7291e2a88(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d001b7291e2a88(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d001b7291e2a88(previous, value):
    return value

def _equal_d001b7291e2a88(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_033c1344def437():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2840392__1aa13108fb._empty_0

def _copy_033c1344def437(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_033c1344def437(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_033c1344def437(previous, value):
    return value

def _equal_033c1344def437(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c53a2ec3e3a94f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_287869___366d30f10d._empty_0

def _copy_c53a2ec3e3a94f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c53a2ec3e3a94f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c53a2ec3e3a94f(previous, value):
    return value

def _equal_c53a2ec3e3a94f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9bd66224a6e8cb():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2896030__c12d481b2c._empty_0

def _copy_9bd66224a6e8cb(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9bd66224a6e8cb(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9bd66224a6e8cb(previous, value):
    return value

def _equal_9bd66224a6e8cb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e8b6f828359f92():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2904834__d33fb2fcd0._empty_0

def _copy_e8b6f828359f92(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e8b6f828359f92(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e8b6f828359f92(previous, value):
    return value

def _equal_e8b6f828359f92(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_04b89e16a7685e():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2905276__a2fda70702._empty_0

def _copy_04b89e16a7685e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_04b89e16a7685e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_04b89e16a7685e(previous, value):
    return value

def _equal_04b89e16a7685e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b7124ed974cce9():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2921673__b558deb72e._empty_0

def _copy_b7124ed974cce9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b7124ed974cce9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b7124ed974cce9(previous, value):
    return value

def _equal_b7124ed974cce9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6b20f5043b6c76():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3043322__5acc6973da._empty_0

def _copy_6b20f5043b6c76(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6b20f5043b6c76(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6b20f5043b6c76(previous, value):
    return value

def _equal_6b20f5043b6c76(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_340a7503ee3532():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3062570__ae13f012fc._empty_0

def _copy_340a7503ee3532(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_340a7503ee3532(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_340a7503ee3532(previous, value):
    return value

def _equal_340a7503ee3532(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e2f079eb7b04cc():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3083747__02a7df3d6e._empty_0

def _copy_e2f079eb7b04cc(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e2f079eb7b04cc(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e2f079eb7b04cc(previous, value):
    return value

def _equal_e2f079eb7b04cc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ab08edee022e43():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3115612__9ff89a01b9._empty_0

def _copy_ab08edee022e43(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ab08edee022e43(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ab08edee022e43(previous, value):
    return value

def _equal_ab08edee022e43(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_841a661fc58801():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3144052__32cd7ac609._empty_0

def _copy_841a661fc58801(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_841a661fc58801(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_841a661fc58801(previous, value):
    return value

def _equal_841a661fc58801(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0d90c44fa2d906():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3145035__e0a927a473._empty_0

def _copy_0d90c44fa2d906(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0d90c44fa2d906(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0d90c44fa2d906(previous, value):
    return value

def _equal_0d90c44fa2d906(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_71266edda0224f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3151431__848c213996._empty_0

def _copy_71266edda0224f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_71266edda0224f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_71266edda0224f(previous, value):
    return value

def _equal_71266edda0224f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_37c7058a79cd60():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3154364__d2fe46b715._empty_0

def _copy_37c7058a79cd60(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_37c7058a79cd60(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_37c7058a79cd60(previous, value):
    return value

def _equal_37c7058a79cd60(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c3152b3d257834():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3158664__ab4d6927c5._empty_0

def _copy_c3152b3d257834(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c3152b3d257834(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c3152b3d257834(previous, value):
    return value

def _equal_c3152b3d257834(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4adc419b8179cc():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3166986__46c257ea6d._empty_0

def _copy_4adc419b8179cc(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4adc419b8179cc(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4adc419b8179cc(previous, value):
    return value

def _equal_4adc419b8179cc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1ebdfed1b86f47():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3235922__2d1a240393._empty_0

def _copy_1ebdfed1b86f47(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1ebdfed1b86f47(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1ebdfed1b86f47(previous, value):
    return value

def _equal_1ebdfed1b86f47(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f4dfcd1a2fdef1():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3273115__af0a81fee1._empty_0

def _copy_f4dfcd1a2fdef1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f4dfcd1a2fdef1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f4dfcd1a2fdef1(previous, value):
    return value

def _equal_f4dfcd1a2fdef1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ddc833f9021069():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3275663__4cc2d69500._empty_0

def _copy_ddc833f9021069(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ddc833f9021069(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ddc833f9021069(previous, value):
    return value

def _equal_ddc833f9021069(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d95402e034a9df():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3299065__e3f6af9071._empty_0

def _copy_d95402e034a9df(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d95402e034a9df(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d95402e034a9df(previous, value):
    return value

def _equal_d95402e034a9df(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a9f386c4825d0b():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3300517__da9d7872a5._empty_0

def _copy_a9f386c4825d0b(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a9f386c4825d0b(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a9f386c4825d0b(previous, value):
    return value

def _equal_a9f386c4825d0b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fc7436a98ade84():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3300857__c7c1b9c861._empty_0

def _copy_fc7436a98ade84(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fc7436a98ade84(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_fc7436a98ade84(previous, value):
    return value

def _equal_fc7436a98ade84(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_be8b4cd3c14b00():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3302061__7aa4adac30._empty_0

def _copy_be8b4cd3c14b00(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_be8b4cd3c14b00(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_be8b4cd3c14b00(previous, value):
    return value

def _equal_be8b4cd3c14b00(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_413063a5c36951():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3481235__d389696fa5._empty_0

def _copy_413063a5c36951(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_413063a5c36951(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_413063a5c36951(previous, value):
    return value

def _equal_413063a5c36951(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d4160d3b30b273():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3522977__8069e576bc._empty_0

def _copy_d4160d3b30b273(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d4160d3b30b273(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d4160d3b30b273(previous, value):
    return value

def _equal_d4160d3b30b273(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_08ffefdd3fcda8():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3553275__3e4fc65d07._empty_0

def _copy_08ffefdd3fcda8(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_08ffefdd3fcda8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_08ffefdd3fcda8(previous, value):
    return value

def _equal_08ffefdd3fcda8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0a0a49ecd76e55():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3561868__15fc5bc936._empty_0

def _copy_0a0a49ecd76e55(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0a0a49ecd76e55(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0a0a49ecd76e55(previous, value):
    return value

def _equal_0a0a49ecd76e55(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_380cb22d94d296():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_42067____920a16fece._empty_0

def _copy_380cb22d94d296(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_380cb22d94d296(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_380cb22d94d296(previous, value):
    return value

def _equal_380cb22d94d296(left, right):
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

def _zero_eb233ae7ec0ecb():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(0, [])

def _copy_eb233ae7ec0ecb(value, deep=False):
    if value.tag == 0:
        return value
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(1, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(1, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(1, [_Cell(_copy_3111e9bac0a4c6(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(2, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(2, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(2, [_Cell(_copy_679aa36bb6aaa0(value.cells[0].get(), deep))])
    if value.tag == 3:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(3, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(3, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(3, [_Cell(_copy_27cd7051421fce(value.cells[0].get(), deep)), _Cell(_copy_d342069ceb08bf(value.cells[1].get(), deep)), _Cell(_copy_93b191bac5e747(value.cells[2].get(), deep))])
    if value.tag == 4:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(4, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(4, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(5, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(5, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_5c33318bc0189f(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(6, [_Cell(_copy_1aae260824799b(value.cells[0].get(), deep)), _Cell(_copy_1aae260824799b(value.cells[1].get(), deep)), _Cell(_copy_27cd7051421fce(value.cells[2].get(), deep))])
    if value.tag == 7:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(7, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(7, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[1].get(), deep))])
    if value.tag == 8:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(8, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(8, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 9:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(9, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(9, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(9, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[1].get(), deep))])
    if value.tag == 10:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(10, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(10, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[1].get(), deep)), _Cell(_copy_39bb3350807375(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 11:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(11, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9b64e263fc6eb7(value.cells[1].get(), deep)), _Cell(_copy_1aae260824799b(value.cells[2].get(), deep))])
    if value.tag == 12:
        return value
    if value.tag == 13:
        return value
    if value.tag == 14:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(14, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(14, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(14, [_Cell(_copy_30fda24e44bee9(value.cells[0].get(), deep))])
    if value.tag == 15:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(15, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_1aae260824799b(value.cells[3].get(), deep))])
    if value.tag == 16:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(16, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(16, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(16, [_Cell(_copy_210bbac11e06fc(value.cells[0].get(), deep)), _Cell(_copy_2e8aebae9ba86c(value.cells[1].get(), deep)), _Cell(_copy_25cc96c910fd01(value.cells[2].get(), deep)), _Cell(_copy_141885695f4d02(value.cells[3].get(), deep)), _Cell(_copy_b7737ca2bc04cd(value.cells[4].get(), deep))])
    if value.tag == 17:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(17, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(17, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(17, [_Cell(_copy_91e72df0ece0ee(value.cells[0].get(), deep))])
    if value.tag == 18:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(18, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(18, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(18, [_Cell(_copy_91e72df0ece0ee(value.cells[0].get(), deep))])
    if value.tag == 19:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(19, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(19, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(19, [_Cell(_copy_b209fa94b10f2f(value.cells[0].get(), deep))])
    if value.tag == 20:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(20, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(20, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(20, [_Cell(_copy_b209fa94b10f2f(value.cells[0].get(), deep))])
    if value.tag == 21:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(21, [_Cell(_copy_1aae260824799b(value.cells[0].get(), deep))])
    if value.tag == 22:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(22, [_Cell(_copy_1aae260824799b(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_d083daac3f9b57(value.cells[2].get(), deep))])
    if value.tag == 23:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(23, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(23, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(23, [_Cell(_copy_41e3a8140b1dac(value.cells[0].get(), deep))])
    if value.tag == 24:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(24, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(24, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(24, [_Cell(_copy_39bb3350807375(value.cells[0].get(), deep))])
    if value.tag == 25:
        return value
    if value.tag == 26:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(26, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(26, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(26, [_Cell(_copy_ffce43a2dceff5(value.cells[0].get(), deep))])
    if value.tag == 27:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(27, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(27, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(27, [_Cell(_copy_74c20f3cdb20e0(value.cells[0].get(), deep))])
    if value.tag == 28:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(28, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(28, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(28, [_Cell(_copy_9a9e791ec9e39a(value.cells[0].get(), deep))])
    if value.tag == 29:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(29, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(29, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(29, [_Cell(_copy_7424c7e17a3e12(value.cells[0].get(), deep))])
    if value.tag == 30:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(30, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(30, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(30, [_Cell(_copy_dd48bdda852098(value.cells[0].get(), deep)), _Cell(_copy_05a60ab8f6c143(value.cells[1].get(), deep))])
    if value.tag == 31:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(31, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(31, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(31, [_Cell(_copy_80499b7d1aa796(value.cells[0].get(), deep))])
    if value.tag == 32:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(32, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(32, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(), payload[5].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(32, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[3].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[4].get(), deep)), _Cell(_copy_27cd7051421fce(value.cells[5].get(), deep))])
    if value.tag == 33:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(33, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(33, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(33, [_Cell(_copy_7c3ac6bf4084f8(value.cells[0].get(), deep))])
    if value.tag == 34:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(34, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(34, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(34, [_Cell(_copy_61af7230b68b57(value.cells[0].get(), deep))])
    if value.tag == 35:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d(35, [_Cell(_copy_30fda24e44bee9(value.cells[0].get(), deep)), _Cell(_copy_c8a15a38a62e26(value.cells[1].get(), deep))])
    if value.tag == 36:
        return value
    if value.tag == 37:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_eb233ae7ec0ecb(value, operands):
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
    retained = _copy_eb233ae7ec0ecb(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_eb233ae7ec0ecb(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5058____6ee835f46d) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_3111e9bac0a4c6(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_679aa36bb6aaa0(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_27cd7051421fce(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d342069ceb08bf(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_93b191bac5e747(previous.cells[2].value, values[2])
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
        previous.cells[0].value = _store_91e72df0ece0ee(previous.cells[0].value, values[0])
        return previous
    if value.tag == 18:
        previous.cells[0].value = _store_91e72df0ece0ee(previous.cells[0].value, values[0])
        return previous
    if value.tag == 19:
        previous.cells[0].value = _store_b209fa94b10f2f(previous.cells[0].value, values[0])
        return previous
    if value.tag == 20:
        previous.cells[0].value = _store_b209fa94b10f2f(previous.cells[0].value, values[0])
        return previous
    if value.tag == 21:
        previous.cells[0].value = _store_1aae260824799b(previous.cells[0].value, values[0])
        return previous
    if value.tag == 22:
        previous.cells[0].value = _store_1aae260824799b(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_d083daac3f9b57(previous.cells[2].value, values[2])
        return previous
    if value.tag == 23:
        previous.cells[0].value = _store_41e3a8140b1dac(previous.cells[0].value, values[0])
        return previous
    if value.tag == 24:
        previous.cells[0].value = _store_39bb3350807375(previous.cells[0].value, values[0])
        return previous
    if value.tag == 25:
        return previous
    if value.tag == 26:
        previous.cells[0].value = _store_ffce43a2dceff5(previous.cells[0].value, values[0])
        return previous
    if value.tag == 27:
        previous.cells[0].value = _store_74c20f3cdb20e0(previous.cells[0].value, values[0])
        return previous
    if value.tag == 28:
        previous.cells[0].value = _store_9a9e791ec9e39a(previous.cells[0].value, values[0])
        return previous
    if value.tag == 29:
        previous.cells[0].value = _store_7424c7e17a3e12(previous.cells[0].value, values[0])
        return previous
    if value.tag == 30:
        previous.cells[0].value = _store_dd48bdda852098(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_05a60ab8f6c143(previous.cells[1].value, values[1])
        return previous
    if value.tag == 31:
        previous.cells[0].value = _store_80499b7d1aa796(previous.cells[0].value, values[0])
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
        previous.cells[0].value = _store_7c3ac6bf4084f8(previous.cells[0].value, values[0])
        return previous
    if value.tag == 34:
        previous.cells[0].value = _store_61af7230b68b57(previous.cells[0].value, values[0])
        return previous
    if value.tag == 35:
        previous.cells[0].value = _store_30fda24e44bee9(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c8a15a38a62e26(previous.cells[1].value, values[1])
        return previous
    if value.tag == 36:
        return previous
    if value.tag == 37:
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_eb233ae7ec0ecb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_3111e9bac0a4c6(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_679aa36bb6aaa0(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_27cd7051421fce(left.cells[0].get(), right.cells[0].get()) and _equal_d342069ceb08bf(left.cells[1].get(), right.cells[1].get()) and _equal_93b191bac5e747(left.cells[2].get(), right.cells[2].get())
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
        return _equal_91e72df0ece0ee(left.cells[0].get(), right.cells[0].get())
    if left.tag == 18:
        return _equal_91e72df0ece0ee(left.cells[0].get(), right.cells[0].get())
    if left.tag == 19:
        return _equal_b209fa94b10f2f(left.cells[0].get(), right.cells[0].get())
    if left.tag == 20:
        return _equal_b209fa94b10f2f(left.cells[0].get(), right.cells[0].get())
    if left.tag == 21:
        return _equal_1aae260824799b(left.cells[0].get(), right.cells[0].get())
    if left.tag == 22:
        return _equal_1aae260824799b(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_d083daac3f9b57(left.cells[2].get(), right.cells[2].get())
    if left.tag == 23:
        return _equal_41e3a8140b1dac(left.cells[0].get(), right.cells[0].get())
    if left.tag == 24:
        return _equal_39bb3350807375(left.cells[0].get(), right.cells[0].get())
    if left.tag == 25:
        return True
    if left.tag == 26:
        return _equal_ffce43a2dceff5(left.cells[0].get(), right.cells[0].get())
    if left.tag == 27:
        return _equal_74c20f3cdb20e0(left.cells[0].get(), right.cells[0].get())
    if left.tag == 28:
        return _equal_9a9e791ec9e39a(left.cells[0].get(), right.cells[0].get())
    if left.tag == 29:
        return _equal_7424c7e17a3e12(left.cells[0].get(), right.cells[0].get())
    if left.tag == 30:
        return _equal_dd48bdda852098(left.cells[0].get(), right.cells[0].get()) and _equal_05a60ab8f6c143(left.cells[1].get(), right.cells[1].get())
    if left.tag == 31:
        return _equal_80499b7d1aa796(left.cells[0].get(), right.cells[0].get())
    if left.tag == 32:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_f1ca25e7a6e0a6(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_25eaeffadb79e2(left.cells[3].get(), right.cells[3].get()) and _equal_f1ca25e7a6e0a6(left.cells[4].get(), right.cells[4].get()) and _equal_27cd7051421fce(left.cells[5].get(), right.cells[5].get())
    if left.tag == 33:
        return _equal_7c3ac6bf4084f8(left.cells[0].get(), right.cells[0].get())
    if left.tag == 34:
        return _equal_61af7230b68b57(left.cells[0].get(), right.cells[0].get())
    if left.tag == 35:
        return _equal_30fda24e44bee9(left.cells[0].get(), right.cells[0].get()) and _equal_c8a15a38a62e26(left.cells[1].get(), right.cells[1].get())
    if left.tag == 36:
        return True
    if left.tag == 37:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c8a15a38a62e26():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3564____1f7d1673ab._empty_0

def _copy_c8a15a38a62e26(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3564____1f7d1673ab(1, [_Cell(_copy_ac8d6b94b57e93(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c8a15a38a62e26(value, operands):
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

def _store_c8a15a38a62e26(previous, value):
    return value

def _equal_c8a15a38a62e26(left, right):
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
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(6, [_Cell(_copy_7e63b515a27210(value.cells[0].get(), deep))])
    if value.tag == 7:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(7, [_Cell(_copy_b97954e9f8bd2e(value.cells[0].get(), deep))])
    if value.tag == 8:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1aae260824799b(value, operands):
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
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 6:
        return _equal_7e63b515a27210(left._read(0), right._read(0))
    if left.tag == 7:
        return _equal_b97954e9f8bd2e(left._read(0), right._read(0))
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_e9e61dff03e128():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4449____47a2c38284._empty_0

def _copy_e9e61dff03e128(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4449____47a2c38284(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e9e61dff03e128(value, operands):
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

def _store_e9e61dff03e128(previous, value):
    return value

def _equal_e9e61dff03e128(left, right):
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
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_zero_b6846073b9ad5b(), _zero_1b70f491f92c94(), _zero_1aae260824799b(), _zero_27cd7051421fce(), _zero_33e0dd155dffea(), _zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_270df70fcdffa4(), _zero_64335ca40b48de(), _zero_a446f50c91a1a6(), _zero_c6ead18a6f32c4())

def _copy_d2570de331b3bc(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_copy_b6846073b9ad5b(value._read(0), deep), _copy_1b70f491f92c94(value._read(1), deep), _copy_1aae260824799b(value._read(2), deep), _copy_27cd7051421fce(value._read(3), deep), _copy_33e0dd155dffea(value._read(4), deep), _copy_1aae260824799b(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_270df70fcdffa4(value._read(9), deep), _copy_64335ca40b48de(value._read(10), deep), _copy_a446f50c91a1a6(value._read(11), deep), _copy_c6ead18a6f32c4(value._read(12), deep))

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
    return _equal_b6846073b9ad5b(left._read(0), right._read(0)) and _equal_1b70f491f92c94(left._read(1), right._read(1)) and _equal_1aae260824799b(left._read(2), right._read(2)) and _equal_27cd7051421fce(left._read(3), right._read(3)) and _equal_33e0dd155dffea(left._read(4), right._read(4)) and _equal_1aae260824799b(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_270df70fcdffa4(left._read(9), right._read(9)) and _equal_64335ca40b48de(left._read(10), right._read(10)) and _equal_a446f50c91a1a6(left._read(11), right._read(11)) and _equal_c6ead18a6f32c4(left._read(12), right._read(12))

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

def _zero_b2a23e7abc04f4():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_13978____83cde6258c(_zero_27cd7051421fce(), _zero_27cd7051421fce(), _zero_d342069ceb08bf(), _zero_cf47aa713f0633())

def _copy_b2a23e7abc04f4(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_13978____83cde6258c(_copy_27cd7051421fce(value._read(0), deep), _copy_27cd7051421fce(value._read(1), deep), _copy_d342069ceb08bf(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_b2a23e7abc04f4(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_13978____83cde6258c):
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

def _equal_b2a23e7abc04f4(left, right):
    return _equal_27cd7051421fce(left._read(0), right._read(0)) and _equal_27cd7051421fce(left._read(1), right._read(1)) and _equal_d342069ceb08bf(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_b9283c66b6da7a():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9608____225ccbf480(_zero_c4c6dfa582008f(), _zero_4a8100a3c7b3e2(), _zero_30fda24e44bee9(), _zero_25eaeffadb79e2())

def _copy_b9283c66b6da7a(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9608____225ccbf480(_copy_c4c6dfa582008f(value._read(0), deep), _copy_4a8100a3c7b3e2(value._read(1), deep), _copy_30fda24e44bee9(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_b9283c66b6da7a(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9608____225ccbf480):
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

def _equal_b9283c66b6da7a(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_4a8100a3c7b3e2(left._read(1), right._read(1)) and _equal_30fda24e44bee9(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_9ca7d620f69c06():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9100____851647ecbd(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_9ca7d620f69c06(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9100____851647ecbd(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_9ca7d620f69c06(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9100____851647ecbd):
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

def _equal_9ca7d620f69c06(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_9cbca60c8dc0b2():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10320__d95f351603(_zero_1aae260824799b(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_9cbca60c8dc0b2(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10320__d95f351603(_copy_1aae260824799b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_9cbca60c8dc0b2(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10320__d95f351603):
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

def _equal_9cbca60c8dc0b2(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_5d7a1d7716c60d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8562____2b96bdcc49(_zero_be596f1864d39b(), _zero_1aae260824799b())

def _copy_5d7a1d7716c60d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8562____2b96bdcc49(_copy_be596f1864d39b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep))

def _store_5d7a1d7716c60d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8562____2b96bdcc49):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_1aae260824799b(previous._peek(1), field1))
    return previous

def _equal_5d7a1d7716c60d(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1))

def _zero_5b36661f8ebd1e():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8819____0bb5c0e110(_zero_61af7230b68b57(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_5b36661f8ebd1e(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8819____0bb5c0e110(_copy_61af7230b68b57(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_5b36661f8ebd1e(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8819____0bb5c0e110):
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

def _equal_5b36661f8ebd1e(left, right):
    return _equal_61af7230b68b57(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_3ba67fa93a619e():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9225____62c5e36c9b(_zero_cf47aa713f0633())

def _copy_3ba67fa93a619e(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9225____62c5e36c9b(_copy_cf47aa713f0633(value._read(0), deep))

def _store_3ba67fa93a619e(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9225____62c5e36c9b):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_3ba67fa93a619e(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_5ccbfea17c637b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13296____b537375246(_zero_1aae260824799b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_5ccbfea17c637b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13296____b537375246(_copy_1aae260824799b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_5ccbfea17c637b(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13296____b537375246):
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

def _equal_5ccbfea17c637b(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_a1127f52006fa3():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10507____4feb1d94df(_zero_1aae260824799b(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_1aae260824799b())

def _copy_a1127f52006fa3(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10507____4feb1d94df(_copy_1aae260824799b(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_1aae260824799b(value._read(3), deep))

def _store_a1127f52006fa3(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10507____4feb1d94df):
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

def _equal_a1127f52006fa3(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_1aae260824799b(left._read(3), right._read(3))

def _zero_9f63102b5d6e85():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2125____c51c93d58d(_zero_8a7eabb444e796())

def _copy_9f63102b5d6e85(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2125____c51c93d58d(_copy_8a7eabb444e796(value._read(0), deep))

def _store_9f63102b5d6e85(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2125____c51c93d58d):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_9f63102b5d6e85(left, right):
    return _equal_8a7eabb444e796(left._read(0), right._read(0))

def _zero_4597b6a4003073():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10217____fcdafac609(_zero_1aae260824799b(), _zero_1aae260824799b(), _zero_1aae260824799b(), _zero_25eaeffadb79e2())

def _copy_4597b6a4003073(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10217____fcdafac609(_copy_1aae260824799b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_1aae260824799b(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_4597b6a4003073(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10217____fcdafac609):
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

def _equal_4597b6a4003073(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_1aae260824799b(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_d9f2a1e533701d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19441____6e58dfecb5(_zero_f1ca25e7a6e0a6(), _zero_a6c453af4b1e8d())

def _copy_d9f2a1e533701d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19441____6e58dfecb5(_copy_f1ca25e7a6e0a6(value._read(0), deep), _copy_a6c453af4b1e8d(value._read(1), deep))

def _store_d9f2a1e533701d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19441____6e58dfecb5):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_d9f2a1e533701d(left, right):
    return _equal_f1ca25e7a6e0a6(left._read(0), right._read(0)) and _equal_a6c453af4b1e8d(left._read(1), right._read(1))

def _zero_8ffab21310683d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9502___b152a9a30d(_zero_c4c6dfa582008f(), _zero_4a8100a3c7b3e2(), _zero_9ac46bd487e389())

def _copy_8ffab21310683d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9502___b152a9a30d(_copy_c4c6dfa582008f(value._read(0), deep), _copy_4a8100a3c7b3e2(value._read(1), deep), _copy_9ac46bd487e389(value._read(2), deep))

def _store_8ffab21310683d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9502___b152a9a30d):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_8ffab21310683d(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_4a8100a3c7b3e2(left._read(1), right._read(1)) and _equal_9ac46bd487e389(left._read(2), right._read(2))

def _zero_1b53f98275f19f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4104____b128d4b247(_zero_1aae260824799b(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_298aace77e1c8e(), _zero_e9e61dff03e128(), _zero_eb233ae7ec0ecb(), _zero_1aae260824799b(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_f1ca25e7a6e0a6(), _zero_27cd7051421fce())

def _copy_1b53f98275f19f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4104____b128d4b247(_copy_1aae260824799b(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_298aace77e1c8e(value._read(3), deep), _copy_e9e61dff03e128(value._read(4), deep), _copy_eb233ae7ec0ecb(value._read(5), deep), _copy_1aae260824799b(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep), _copy_c4c6dfa582008f(value._read(10), deep), _copy_f1ca25e7a6e0a6(value._read(11), deep), _copy_27cd7051421fce(value._read(12), deep))

def _store_1b53f98275f19f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4104____b128d4b247):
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
    previous._write(4, _store_e9e61dff03e128(previous._peek(4), field4))
    previous._write(5, _store_eb233ae7ec0ecb(previous._peek(5), field5))
    previous._write(6, _store_1aae260824799b(previous._peek(6), field6))
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_1b53f98275f19f(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_298aace77e1c8e(left._read(3), right._read(3)) and _equal_e9e61dff03e128(left._read(4), right._read(4)) and _equal_eb233ae7ec0ecb(left._read(5), right._read(5)) and _equal_1aae260824799b(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9)) and _equal_c4c6dfa582008f(left._read(10), right._read(10)) and _equal_f1ca25e7a6e0a6(left._read(11), right._read(11)) and _equal_27cd7051421fce(left._read(12), right._read(12))

def _zero_35c05e390ddf62():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_9915____0ca95e8bc4(_zero_cf47aa713f0633(), _zero_1aae260824799b(), _zero_f2f00db82a41ab(), _zero_f2f00db82a41ab(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633())

def _copy_35c05e390ddf62(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_9915____0ca95e8bc4(_copy_cf47aa713f0633(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_f2f00db82a41ab(value._read(2), deep), _copy_f2f00db82a41ab(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep))

def _store_35c05e390ddf62(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_9915____0ca95e8bc4):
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

def _equal_35c05e390ddf62(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_f2f00db82a41ab(left._read(2), right._read(2)) and _equal_f2f00db82a41ab(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5))

def _zero_45e2195bd45433():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9271____c605815cbe(_zero_1aae260824799b(), _zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_45e2195bd45433(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9271____c605815cbe(_copy_1aae260824799b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_45e2195bd45433(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9271____c605815cbe):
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

def _equal_45e2195bd45433(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_57404477f55a3d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1641____b855bf2b76(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_57404477f55a3d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1641____b855bf2b76(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_57404477f55a3d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1641____b855bf2b76):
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

def _equal_57404477f55a3d(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_d5b77727aab238():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_286417____2beb0395e2(_zero_569433f37b6f87(), _zero_7a39902e5f2be9())

def _copy_d5b77727aab238(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_286417____2beb0395e2(_copy_569433f37b6f87(value._read(0), deep), _copy_7a39902e5f2be9(value._read(1), deep))

def _store_d5b77727aab238(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_286417____2beb0395e2):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_d5b77727aab238(left, right):
    return _equal_569433f37b6f87(left._read(0), right._read(0)) and _equal_7a39902e5f2be9(left._read(1), right._read(1))

def _zero_70dedfb6ca94e4():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4845____1e3e7f4d90(_zero_1aae260824799b(), _zero_1aae260824799b(), _zero_1aae260824799b(), _zero_1aae260824799b(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_70dedfb6ca94e4(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4845____1e3e7f4d90(_copy_1aae260824799b(value._read(0), deep), _copy_1aae260824799b(value._read(1), deep), _copy_1aae260824799b(value._read(2), deep), _copy_1aae260824799b(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_70dedfb6ca94e4(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4845____1e3e7f4d90):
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

def _equal_70dedfb6ca94e4(left, right):
    return _equal_1aae260824799b(left._read(0), right._read(0)) and _equal_1aae260824799b(left._read(1), right._read(1)) and _equal_1aae260824799b(left._read(2), right._read(2)) and _equal_1aae260824799b(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_2779c9b436748b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13603____77620b6d71(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6())

def _copy_2779c9b436748b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13603____77620b6d71(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_f1ca25e7a6e0a6(value._read(5), deep))

def _store_2779c9b436748b(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13603____77620b6d71):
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

def _equal_2779c9b436748b(left, right):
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

def _zero_91e72df0ece0ee():
    return None

def _copy_91e72df0ece0ee(value, deep=False):
    return value

def _store_91e72df0ece0ee(previous, value):
    return value

def _equal_91e72df0ece0ee(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f25e71f44fdeb3():
    return None

def _copy_f25e71f44fdeb3(value, deep=False):
    return value

def _store_f25e71f44fdeb3(previous, value):
    return value

def _equal_f25e71f44fdeb3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_93b191bac5e747():
    return None

def _copy_93b191bac5e747(value, deep=False):
    return value

def _store_93b191bac5e747(previous, value):
    return value

def _equal_93b191bac5e747(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_74c20f3cdb20e0():
    return None

def _copy_74c20f3cdb20e0(value, deep=False):
    return value

def _store_74c20f3cdb20e0(previous, value):
    return value

def _equal_74c20f3cdb20e0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_61af7230b68b57():
    return None

def _copy_61af7230b68b57(value, deep=False):
    return value

def _store_61af7230b68b57(previous, value):
    return value

def _equal_61af7230b68b57(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7c3ac6bf4084f8():
    return None

def _copy_7c3ac6bf4084f8(value, deep=False):
    return value

def _store_7c3ac6bf4084f8(previous, value):
    return value

def _equal_7c3ac6bf4084f8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_679aa36bb6aaa0():
    return None

def _copy_679aa36bb6aaa0(value, deep=False):
    return value

def _store_679aa36bb6aaa0(previous, value):
    return value

def _equal_679aa36bb6aaa0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7424c7e17a3e12():
    return None

def _copy_7424c7e17a3e12(value, deep=False):
    return value

def _store_7424c7e17a3e12(previous, value):
    return value

def _equal_7424c7e17a3e12(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9a9e791ec9e39a():
    return None

def _copy_9a9e791ec9e39a(value, deep=False):
    return value

def _store_9a9e791ec9e39a(previous, value):
    return value

def _equal_9a9e791ec9e39a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b6846073b9ad5b():
    return None

def _copy_b6846073b9ad5b(value, deep=False):
    return value

def _store_b6846073b9ad5b(previous, value):
    return value

def _equal_b6846073b9ad5b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ffce43a2dceff5():
    return None

def _copy_ffce43a2dceff5(value, deep=False):
    return value

def _store_ffce43a2dceff5(previous, value):
    return value

def _equal_ffce43a2dceff5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_05a60ab8f6c143():
    return None

def _copy_05a60ab8f6c143(value, deep=False):
    return value

def _store_05a60ab8f6c143(previous, value):
    return value

def _equal_05a60ab8f6c143(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ee2ba870bd9e7e():
    return None

def _copy_ee2ba870bd9e7e(value, deep=False):
    return value

def _store_ee2ba870bd9e7e(previous, value):
    return value

def _equal_ee2ba870bd9e7e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b97954e9f8bd2e():
    return None

def _copy_b97954e9f8bd2e(value, deep=False):
    return value

def _store_b97954e9f8bd2e(previous, value):
    return value

def _equal_b97954e9f8bd2e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_41e3a8140b1dac():
    return None

def _copy_41e3a8140b1dac(value, deep=False):
    return value

def _store_41e3a8140b1dac(previous, value):
    return value

def _equal_41e3a8140b1dac(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3111e9bac0a4c6():
    return None

def _copy_3111e9bac0a4c6(value, deep=False):
    return value

def _store_3111e9bac0a4c6(previous, value):
    return value

def _equal_3111e9bac0a4c6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7e63b515a27210():
    return None

def _copy_7e63b515a27210(value, deep=False):
    return value

def _store_7e63b515a27210(previous, value):
    return value

def _equal_7e63b515a27210(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b209fa94b10f2f():
    return None

def _copy_b209fa94b10f2f(value, deep=False):
    return value

def _store_b209fa94b10f2f(previous, value):
    return value

def _equal_b209fa94b10f2f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_47fcb0d5eaed1b():
    return None

def _copy_47fcb0d5eaed1b(value, deep=False):
    return value

def _store_47fcb0d5eaed1b(previous, value):
    return value

def _equal_47fcb0d5eaed1b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d083daac3f9b57():
    return None

def _copy_d083daac3f9b57(value, deep=False):
    return value

def _store_d083daac3f9b57(previous, value):
    return value

def _equal_d083daac3f9b57(left, right):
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

def _zero_80499b7d1aa796():
    return None

def _copy_80499b7d1aa796(value, deep=False):
    return value

def _store_80499b7d1aa796(previous, value):
    return value

def _equal_80499b7d1aa796(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_dd48bdda852098():
    return None

def _copy_dd48bdda852098(value, deep=False):
    return value

def _store_dd48bdda852098(previous, value):
    return value

def _equal_dd48bdda852098(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_298aace77e1c8e():
    return None

def _copy_298aace77e1c8e(value, deep=False):
    return value

def _store_298aace77e1c8e(previous, value):
    return value

def _equal_298aace77e1c8e(left, right):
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

def _zero_7997f8e208d943():
    return _Vector([], 0)

def _copy_7997f8e208d943(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_f25e71f44fdeb3(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_7997f8e208d943(previous, value):
    return value

def _equal_7997f8e208d943(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_f25e71f44fdeb3(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_640f52c3ac9628():
    return _Vector([], 0)

def _copy_640f52c3ac9628(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_ee2ba870bd9e7e(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_640f52c3ac9628(previous, value):
    return value

def _equal_640f52c3ac9628(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_ee2ba870bd9e7e(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_609103aea66014():
    return _Vector([], 0)

def _copy_609103aea66014(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_47fcb0d5eaed1b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_609103aea66014(previous, value):
    return value

def _equal_609103aea66014(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_47fcb0d5eaed1b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_569433f37b6f87():
    return None

def _copy_569433f37b6f87(value, deep=False):
    return value

def _store_569433f37b6f87(previous, value):
    return value

def _equal_569433f37b6f87(left, right):
    return left == right

def _zero_7a39902e5f2be9():
    return None

def _copy_7a39902e5f2be9(value, deep=False):
    return value

def _store_7a39902e5f2be9(previous, value):
    return value

def _equal_7a39902e5f2be9(left, right):
    return left == right
