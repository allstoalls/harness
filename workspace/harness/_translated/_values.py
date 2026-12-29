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

def _zero_d05f7a0a3a8c05():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_label_break_3888613___19f31ccabd._empty_0

def _copy_d05f7a0a3a8c05(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d05f7a0a3a8c05(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d05f7a0a3a8c05(previous, value):
    return value

def _equal_d05f7a0a3a8c05(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6e259764a27cd3():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_label_break_3901083___6f4fc4d8bc._empty_0

def _copy_6e259764a27cd3(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6e259764a27cd3(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6e259764a27cd3(previous, value):
    return value

def _equal_6e259764a27cd3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8f47423f5958d3():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_label_break_5474894___3764d0d7a8._empty_0

def _copy_8f47423f5958d3(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8f47423f5958d3(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8f47423f5958d3(previous, value):
    return value

def _equal_8f47423f5958d3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8476b9777b2e6a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_label_break_5487364___cffb0282b0._empty_0

def _copy_8476b9777b2e6a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8476b9777b2e6a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8476b9777b2e6a(previous, value):
    return value

def _equal_8476b9777b2e6a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1e0ec06da1c6e6():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_label_continue_388861_e70b3e9c1d._empty_0

def _copy_1e0ec06da1c6e6(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1e0ec06da1c6e6(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1e0ec06da1c6e6(previous, value):
    return value

def _equal_1e0ec06da1c6e6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_23d590a696c29e():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_label_continue_390108_d58e8828ca._empty_0

def _copy_23d590a696c29e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_23d590a696c29e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_23d590a696c29e(previous, value):
    return value

def _equal_23d590a696c29e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_372ba2c5dc8eae():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_label_continue_547490_ba449257a2._empty_0

def _copy_372ba2c5dc8eae(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_372ba2c5dc8eae(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_372ba2c5dc8eae(previous, value):
    return value

def _equal_372ba2c5dc8eae(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_58c96b03e5bda9():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_label_continue_548737_9861b055ec._empty_0

def _copy_58c96b03e5bda9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_58c96b03e5bda9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_58c96b03e5bda9(previous, value):
    return value

def _equal_58c96b03e5bda9(left, right):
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

def _zero_310731b10849c5():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_140897___4015a273b4._empty_0

def _copy_310731b10849c5(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_310731b10849c5(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_310731b10849c5(previous, value):
    return value

def _equal_310731b10849c5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0488867d2c1c63():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_155623___58ccd715b0._empty_0

def _copy_0488867d2c1c63(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0488867d2c1c63(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0488867d2c1c63(previous, value):
    return value

def _equal_0488867d2c1c63(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_063ffb73e6f8a7():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_156400___83bcc04087._empty_0

def _copy_063ffb73e6f8a7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_063ffb73e6f8a7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_063ffb73e6f8a7(previous, value):
    return value

def _equal_063ffb73e6f8a7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d274a091fd5101():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1603842__da18988a76._empty_0

def _copy_d274a091fd5101(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d274a091fd5101(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d274a091fd5101(previous, value):
    return value

def _equal_d274a091fd5101(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_26489b1f76abed():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1612435__e23f721ac9._empty_0

def _copy_26489b1f76abed(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_26489b1f76abed(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_26489b1f76abed(previous, value):
    return value

def _equal_26489b1f76abed(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6b0b0bdb18365e():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1715571__6c2d41c20c._empty_0

def _copy_6b0b0bdb18365e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6b0b0bdb18365e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6b0b0bdb18365e(previous, value):
    return value

def _equal_6b0b0bdb18365e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d0907091df6e68():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_171986___f877e78d92._empty_0

def _copy_d0907091df6e68(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d0907091df6e68(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d0907091df6e68(previous, value):
    return value

def _equal_d0907091df6e68(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c1f5352b3747c9():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1724164__3b32ed2ab7._empty_0

def _copy_c1f5352b3747c9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c1f5352b3747c9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c1f5352b3747c9(previous, value):
    return value

def _equal_c1f5352b3747c9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b7b44891125a92():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1760988__988666d1eb._empty_0

def _copy_b7b44891125a92(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b7b44891125a92(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b7b44891125a92(previous, value):
    return value

def _equal_b7b44891125a92(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ea2179e07c9aa9():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1768450__eac464e387._empty_0

def _copy_ea2179e07c9aa9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ea2179e07c9aa9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ea2179e07c9aa9(previous, value):
    return value

def _equal_ea2179e07c9aa9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f83d9ee92a1db6():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_1822525__0d37e605a5._empty_0

def _copy_f83d9ee92a1db6(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f83d9ee92a1db6(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f83d9ee92a1db6(previous, value):
    return value

def _equal_f83d9ee92a1db6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_157d442358e3d7():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_185122___75dee7da9c._empty_0

def _copy_157d442358e3d7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_157d442358e3d7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_157d442358e3d7(previous, value):
    return value

def _equal_157d442358e3d7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a837b7b9fc392a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_189013___cc3ba61278._empty_0

def _copy_a837b7b9fc392a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a837b7b9fc392a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a837b7b9fc392a(previous, value):
    return value

def _equal_a837b7b9fc392a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d3856764cb5c4a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_203995___d112c1d4df._empty_0

def _copy_d3856764cb5c4a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d3856764cb5c4a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d3856764cb5c4a(previous, value):
    return value

def _equal_d3856764cb5c4a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_d70b34c57f5ca9():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2064450__f819e216d9._empty_0

def _copy_d70b34c57f5ca9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d70b34c57f5ca9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d70b34c57f5ca9(previous, value):
    return value

def _equal_d70b34c57f5ca9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5a6c118f728ff3():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2235936__6c1e8e1bd1._empty_0

def _copy_5a6c118f728ff3(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5a6c118f728ff3(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5a6c118f728ff3(previous, value):
    return value

def _equal_5a6c118f728ff3(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_acbc430bbadd08():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_224189___e70253c495._empty_0

def _copy_acbc430bbadd08(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_acbc430bbadd08(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_acbc430bbadd08(previous, value):
    return value

def _equal_acbc430bbadd08(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_376fb32ef150d1():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_227854___801d2e3f8f._empty_0

def _copy_376fb32ef150d1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_376fb32ef150d1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_376fb32ef150d1(previous, value):
    return value

def _equal_376fb32ef150d1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f9cfa332c04371():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2297160__4e5ab7bd66._empty_0

def _copy_f9cfa332c04371(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f9cfa332c04371(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f9cfa332c04371(previous, value):
    return value

def _equal_f9cfa332c04371(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_26fa4f2322058d():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2365447__4f7578a6ed._empty_0

def _copy_26fa4f2322058d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_26fa4f2322058d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_26fa4f2322058d(previous, value):
    return value

def _equal_26fa4f2322058d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c78090719ec719():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2417823__83685367d7._empty_0

def _copy_c78090719ec719(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c78090719ec719(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c78090719ec719(previous, value):
    return value

def _equal_c78090719ec719(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_036e66b4f3a75a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2421239__99e4598366._empty_0

def _copy_036e66b4f3a75a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_036e66b4f3a75a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_036e66b4f3a75a(previous, value):
    return value

def _equal_036e66b4f3a75a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_01ca7b39014cf1():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2440622__96acc406b9._empty_0

def _copy_01ca7b39014cf1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_01ca7b39014cf1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_01ca7b39014cf1(previous, value):
    return value

def _equal_01ca7b39014cf1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7bd989dc4c863a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2444783__d161db2217._empty_0

def _copy_7bd989dc4c863a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7bd989dc4c863a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7bd989dc4c863a(previous, value):
    return value

def _equal_7bd989dc4c863a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_35110015aed480():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2453945__3461795d9f._empty_0

def _copy_35110015aed480(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_35110015aed480(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_35110015aed480(previous, value):
    return value

def _equal_35110015aed480(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6de229b0483f14():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2458968__c755e206d4._empty_0

def _copy_6de229b0483f14(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6de229b0483f14(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6de229b0483f14(previous, value):
    return value

def _equal_6de229b0483f14(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_314ecd75d9a18a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2471301__6d2670bfc7._empty_0

def _copy_314ecd75d9a18a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_314ecd75d9a18a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_314ecd75d9a18a(previous, value):
    return value

def _equal_314ecd75d9a18a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2240197d740a6c():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2479083__bec90340b4._empty_0

def _copy_2240197d740a6c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2240197d740a6c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_2240197d740a6c(previous, value):
    return value

def _equal_2240197d740a6c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b3e6a18d60e960():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2525768__bf162a0169._empty_0

def _copy_b3e6a18d60e960(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b3e6a18d60e960(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b3e6a18d60e960(previous, value):
    return value

def _equal_b3e6a18d60e960(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c94997aadbbd45():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_255882___775c2c0cc7._empty_0

def _copy_c94997aadbbd45(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c94997aadbbd45(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c94997aadbbd45(previous, value):
    return value

def _equal_c94997aadbbd45(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_413775f414cadd():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2580009__7bd346be26._empty_0

def _copy_413775f414cadd(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_413775f414cadd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_413775f414cadd(previous, value):
    return value

def _equal_413775f414cadd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6f5bff03c08305():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2584930__6f6ec20686._empty_0

def _copy_6f5bff03c08305(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6f5bff03c08305(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6f5bff03c08305(previous, value):
    return value

def _equal_6f5bff03c08305(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5c9e2fa44869b2():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2612672__6e44de7f5c._empty_0

def _copy_5c9e2fa44869b2(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5c9e2fa44869b2(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5c9e2fa44869b2(previous, value):
    return value

def _equal_5c9e2fa44869b2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f82d62b08e3930():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2617495__127e71856b._empty_0

def _copy_f82d62b08e3930(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f82d62b08e3930(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f82d62b08e3930(previous, value):
    return value

def _equal_f82d62b08e3930(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_19c9c7cf29ea04():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2625714__bd2541e139._empty_0

def _copy_19c9c7cf29ea04(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_19c9c7cf29ea04(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_19c9c7cf29ea04(previous, value):
    return value

def _equal_19c9c7cf29ea04(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_76dc3422eb6619():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2627800__52236899fc._empty_0

def _copy_76dc3422eb6619(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_76dc3422eb6619(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_76dc3422eb6619(previous, value):
    return value

def _equal_76dc3422eb6619(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a3597956c40150():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2756473__5873c9d956._empty_0

def _copy_a3597956c40150(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a3597956c40150(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a3597956c40150(previous, value):
    return value

def _equal_a3597956c40150(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7398b6341515e8():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2760018__bc04b771b8._empty_0

def _copy_7398b6341515e8(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7398b6341515e8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7398b6341515e8(previous, value):
    return value

def _equal_7398b6341515e8(left, right):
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

def _zero_9232fe0f972cab():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_280485___3e4ea2cf91._empty_0

def _copy_9232fe0f972cab(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9232fe0f972cab(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9232fe0f972cab(previous, value):
    return value

def _equal_9232fe0f972cab(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4a72aac2ba119c():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2851231__08f6524f70._empty_0

def _copy_4a72aac2ba119c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4a72aac2ba119c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4a72aac2ba119c(previous, value):
    return value

def _equal_4a72aac2ba119c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_475074f040b628():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2852938__5ffd5a1fd0._empty_0

def _copy_475074f040b628(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_475074f040b628(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_475074f040b628(previous, value):
    return value

def _equal_475074f040b628(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3925fbc66090c1():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2859716__c97ddeb9be._empty_0

def _copy_3925fbc66090c1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3925fbc66090c1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3925fbc66090c1(previous, value):
    return value

def _equal_3925fbc66090c1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bdc4a8dfb01add():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2869918__2616d8a30b._empty_0

def _copy_bdc4a8dfb01add(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bdc4a8dfb01add(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_bdc4a8dfb01add(previous, value):
    return value

def _equal_bdc4a8dfb01add(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c018d496bedf9f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_289078___e2fe1e71ba._empty_0

def _copy_c018d496bedf9f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c018d496bedf9f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c018d496bedf9f(previous, value):
    return value

def _equal_c018d496bedf9f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7c62a64a1026bf():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2925556__b40224baec._empty_0

def _copy_7c62a64a1026bf(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7c62a64a1026bf(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7c62a64a1026bf(previous, value):
    return value

def _equal_7c62a64a1026bf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_477421f83a3af0():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2934360__6bfe7b1d90._empty_0

def _copy_477421f83a3af0(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_477421f83a3af0(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_477421f83a3af0(previous, value):
    return value

def _equal_477421f83a3af0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_20181dcb0d951b():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2934802__ed695c4301._empty_0

def _copy_20181dcb0d951b(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_20181dcb0d951b(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_20181dcb0d951b(previous, value):
    return value

def _equal_20181dcb0d951b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ed5840d1dcb490():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_2951199__af43c70bee._empty_0

def _copy_ed5840d1dcb490(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ed5840d1dcb490(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ed5840d1dcb490(previous, value):
    return value

def _equal_ed5840d1dcb490(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4aaf4a539e28d9():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3072848__d237bb1788._empty_0

def _copy_4aaf4a539e28d9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4aaf4a539e28d9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4aaf4a539e28d9(previous, value):
    return value

def _equal_4aaf4a539e28d9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_65cc85aaec04f1():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3092096__4a2b7c0f44._empty_0

def _copy_65cc85aaec04f1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_65cc85aaec04f1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_65cc85aaec04f1(previous, value):
    return value

def _equal_65cc85aaec04f1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0063bae12abe30():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3113273__ceb3ae817d._empty_0

def _copy_0063bae12abe30(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0063bae12abe30(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0063bae12abe30(previous, value):
    return value

def _equal_0063bae12abe30(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5775c3adc2c63e():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3145138__2b78667831._empty_0

def _copy_5775c3adc2c63e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5775c3adc2c63e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5775c3adc2c63e(previous, value):
    return value

def _equal_5775c3adc2c63e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_636dd7a8864542():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_317353___7af82e57ec._empty_0

def _copy_636dd7a8864542(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_636dd7a8864542(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_636dd7a8864542(previous, value):
    return value

def _equal_636dd7a8864542(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_336390d9eb4079():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3173578__8517a9ccde._empty_0

def _copy_336390d9eb4079(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_336390d9eb4079(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_336390d9eb4079(previous, value):
    return value

def _equal_336390d9eb4079(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_33b08e4cb7ee6c():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3174561__b5e0a1dc4f._empty_0

def _copy_33b08e4cb7ee6c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_33b08e4cb7ee6c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_33b08e4cb7ee6c(previous, value):
    return value

def _equal_33b08e4cb7ee6c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_507e3fb678c395():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3180957__472a4d36c2._empty_0

def _copy_507e3fb678c395(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_507e3fb678c395(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_507e3fb678c395(previous, value):
    return value

def _equal_507e3fb678c395(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b237050048a9aa():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3183890__72c8f7dfd8._empty_0

def _copy_b237050048a9aa(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b237050048a9aa(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b237050048a9aa(previous, value):
    return value

def _equal_b237050048a9aa(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0230a8164e5f36():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3188190__73a62c70d3._empty_0

def _copy_0230a8164e5f36(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0230a8164e5f36(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0230a8164e5f36(previous, value):
    return value

def _equal_0230a8164e5f36(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9c755fec523036():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3196512__cc89adc15f._empty_0

def _copy_9c755fec523036(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9c755fec523036(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9c755fec523036(previous, value):
    return value

def _equal_9c755fec523036(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0b954058b7fc44():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3265448__840f35f6a6._empty_0

def _copy_0b954058b7fc44(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0b954058b7fc44(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0b954058b7fc44(previous, value):
    return value

def _equal_0b954058b7fc44(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0809d9f87c65c1():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3302646__f8150a1479._empty_0

def _copy_0809d9f87c65c1(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0809d9f87c65c1(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0809d9f87c65c1(previous, value):
    return value

def _equal_0809d9f87c65c1(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_80a411b0c6afa2():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3305194__63fa1f670e._empty_0

def _copy_80a411b0c6afa2(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_80a411b0c6afa2(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_80a411b0c6afa2(previous, value):
    return value

def _equal_80a411b0c6afa2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c4b7a0655cbde4():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3328599__222eddcf84._empty_0

def _copy_c4b7a0655cbde4(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c4b7a0655cbde4(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c4b7a0655cbde4(previous, value):
    return value

def _equal_c4b7a0655cbde4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_93d14009d88c1f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3330051__65e026ddb2._empty_0

def _copy_93d14009d88c1f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_93d14009d88c1f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_93d14009d88c1f(previous, value):
    return value

def _equal_93d14009d88c1f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3a1a10a31d3bf5():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3330391__cd02072468._empty_0

def _copy_3a1a10a31d3bf5(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3a1a10a31d3bf5(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3a1a10a31d3bf5(previous, value):
    return value

def _equal_3a1a10a31d3bf5(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5cea004276f22f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3331595__00987af8a6._empty_0

def _copy_5cea004276f22f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5cea004276f22f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5cea004276f22f(previous, value):
    return value

def _equal_5cea004276f22f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_cc03c09ee7bf6d():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3485775__bd4ff85f16._empty_0

def _copy_cc03c09ee7bf6d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_cc03c09ee7bf6d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_cc03c09ee7bf6d(previous, value):
    return value

def _equal_cc03c09ee7bf6d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b6b6f0de12f376():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3491564__4f449404ef._empty_0

def _copy_b6b6f0de12f376(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b6b6f0de12f376(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b6b6f0de12f376(previous, value):
    return value

def _equal_b6b6f0de12f376(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5aadec51fd6502():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3495875__a3fc98110f._empty_0

def _copy_5aadec51fd6502(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5aadec51fd6502(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5aadec51fd6502(previous, value):
    return value

def _equal_5aadec51fd6502(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1ec6c81900ddcd():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3519769__a46a624b6f._empty_0

def _copy_1ec6c81900ddcd(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1ec6c81900ddcd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1ec6c81900ddcd(previous, value):
    return value

def _equal_1ec6c81900ddcd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ab1d77a0898eb2():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3521054__5896726ca8._empty_0

def _copy_ab1d77a0898eb2(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ab1d77a0898eb2(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ab1d77a0898eb2(previous, value):
    return value

def _equal_ab1d77a0898eb2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9c11647357ad24():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3599297__08ad80e660._empty_0

def _copy_9c11647357ad24(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9c11647357ad24(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9c11647357ad24(previous, value):
    return value

def _equal_9c11647357ad24(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a4967ba341669a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3641039__9e22ba7f4d._empty_0

def _copy_a4967ba341669a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a4967ba341669a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a4967ba341669a(previous, value):
    return value

def _equal_a4967ba341669a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_20138bca7d331e():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3770764__41f87a4037._empty_0

def _copy_20138bca7d331e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_20138bca7d331e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_20138bca7d331e(previous, value):
    return value

def _equal_20138bca7d331e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bc0985d3e051d6():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3828518__34652cf432._empty_0

def _copy_bc0985d3e051d6(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bc0985d3e051d6(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_bc0985d3e051d6(previous, value):
    return value

def _equal_bc0985d3e051d6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9892b2cc383fb6():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_3837111__145691cb89._empty_0

def _copy_9892b2cc383fb6(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9892b2cc383fb6(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9892b2cc383fb6(previous, value):
    return value

def _equal_9892b2cc383fb6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c89c6ff9d446e7():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4001552__e071b850b5._empty_0

def _copy_c89c6ff9d446e7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c89c6ff9d446e7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c89c6ff9d446e7(previous, value):
    return value

def _equal_c89c6ff9d446e7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_37d21f4cc8b4ee():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4005648__01ba9df364._empty_0

def _copy_37d21f4cc8b4ee(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_37d21f4cc8b4ee(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_37d21f4cc8b4ee(previous, value):
    return value

def _equal_37d21f4cc8b4ee(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c131596f13ae5f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4134039__f3728f9902._empty_0

def _copy_c131596f13ae5f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c131596f13ae5f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c131596f13ae5f(previous, value):
    return value

def _equal_c131596f13ae5f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_f0ac3a60a5b7d6():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4147455__c4a846f6ca._empty_0

def _copy_f0ac3a60a5b7d6(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f0ac3a60a5b7d6(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f0ac3a60a5b7d6(previous, value):
    return value

def _equal_f0ac3a60a5b7d6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_9761494185e2fd():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4162198__20998a61ae._empty_0

def _copy_9761494185e2fd(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9761494185e2fd(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9761494185e2fd(previous, value):
    return value

def _equal_9761494185e2fd(left, right):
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

def _zero_d2c228aa796676():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4221849__aa6930ab52._empty_0

def _copy_d2c228aa796676(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d2c228aa796676(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d2c228aa796676(previous, value):
    return value

def _equal_d2c228aa796676(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e2e738f7ad64ad():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4247600__85efaa4752._empty_0

def _copy_e2e738f7ad64ad(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e2e738f7ad64ad(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e2e738f7ad64ad(previous, value):
    return value

def _equal_e2e738f7ad64ad(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_961a11867d8ed2():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4251049__4efa205c3b._empty_0

def _copy_961a11867d8ed2(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_961a11867d8ed2(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_961a11867d8ed2(previous, value):
    return value

def _equal_961a11867d8ed2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2149ad12f5337f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4294397__545031577a._empty_0

def _copy_2149ad12f5337f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2149ad12f5337f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_2149ad12f5337f(previous, value):
    return value

def _equal_2149ad12f5337f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_8b8c5b1e9685d6():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4385568__fb8fd96b5e._empty_0

def _copy_8b8c5b1e9685d6(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8b8c5b1e9685d6(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_8b8c5b1e9685d6(previous, value):
    return value

def _equal_8b8c5b1e9685d6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_29caac3df19148():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4413592__034e1c6596._empty_0

def _copy_29caac3df19148(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_29caac3df19148(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_29caac3df19148(previous, value):
    return value

def _equal_29caac3df19148(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e1ea00aa2b07b8():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4501968__3f013a548f._empty_0

def _copy_e1ea00aa2b07b8(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e1ea00aa2b07b8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e1ea00aa2b07b8(previous, value):
    return value

def _equal_e1ea00aa2b07b8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_71b0715e2fd69a():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4513837__904287a8f4._empty_0

def _copy_71b0715e2fd69a(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_71b0715e2fd69a(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_71b0715e2fd69a(previous, value):
    return value

def _equal_71b0715e2fd69a(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_64d7bcf5e4fe54():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4518229__ea1a8c3782._empty_0

def _copy_64d7bcf5e4fe54(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_64d7bcf5e4fe54(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_64d7bcf5e4fe54(previous, value):
    return value

def _equal_64d7bcf5e4fe54(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_634e9286931aeb():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4546244__ffea4e1e96._empty_0

def _copy_634e9286931aeb(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_634e9286931aeb(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_634e9286931aeb(previous, value):
    return value

def _equal_634e9286931aeb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_6bb0504f6d12ea():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4554837__93267710f0._empty_0

def _copy_6bb0504f6d12ea(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6bb0504f6d12ea(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6bb0504f6d12ea(previous, value):
    return value

def _equal_6bb0504f6d12ea(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ecd4225b31225d():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4790263__c612d25419._empty_0

def _copy_ecd4225b31225d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ecd4225b31225d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ecd4225b31225d(previous, value):
    return value

def _equal_ecd4225b31225d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7fbee311056a6d():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4816592__5ed77bfeff._empty_0

def _copy_7fbee311056a6d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7fbee311056a6d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7fbee311056a6d(previous, value):
    return value

def _equal_7fbee311056a6d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_bf679f236e7b96():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4816764__0e662fc56f._empty_0

def _copy_bf679f236e7b96(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bf679f236e7b96(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_bf679f236e7b96(previous, value):
    return value

def _equal_bf679f236e7b96(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c34c784fb605ba():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4904948__23d84a66d0._empty_0

def _copy_c34c784fb605ba(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c34c784fb605ba(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c34c784fb605ba(previous, value):
    return value

def _equal_c34c784fb605ba(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_32cbb6ed6bb8f7():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4960394__fbcc90bbbf._empty_0

def _copy_32cbb6ed6bb8f7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_32cbb6ed6bb8f7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_32cbb6ed6bb8f7(previous, value):
    return value

def _equal_32cbb6ed6bb8f7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_4be9a871bc65b4():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4980315__f2e2035d3d._empty_0

def _copy_4be9a871bc65b4(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4be9a871bc65b4(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4be9a871bc65b4(previous, value):
    return value

def _equal_4be9a871bc65b4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3c0ab21e31224c():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_4991403__ab676a8db1._empty_0

def _copy_3c0ab21e31224c(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3c0ab21e31224c(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3c0ab21e31224c(previous, value):
    return value

def _equal_3c0ab21e31224c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_0bacc70d58b548():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5022887__f901edca8f._empty_0

def _copy_0bacc70d58b548(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_0bacc70d58b548(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_0bacc70d58b548(previous, value):
    return value

def _equal_0bacc70d58b548(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_fa26a45e0e4ea9():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5048903__34b6018f11._empty_0

def _copy_fa26a45e0e4ea9(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_fa26a45e0e4ea9(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_fa26a45e0e4ea9(previous, value):
    return value

def _equal_fa26a45e0e4ea9(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_5b1863717d4b3b():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5160417__43fed61f6c._empty_0

def _copy_5b1863717d4b3b(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5b1863717d4b3b(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_5b1863717d4b3b(previous, value):
    return value

def _equal_5b1863717d4b3b(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c8bc952c77eead():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5180175__0a75414aa7._empty_0

def _copy_c8bc952c77eead(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c8bc952c77eead(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c8bc952c77eead(previous, value):
    return value

def _equal_c8bc952c77eead(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_220c58f9592d3e():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5180674__0b89166b12._empty_0

def _copy_220c58f9592d3e(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_220c58f9592d3e(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_220c58f9592d3e(previous, value):
    return value

def _equal_220c58f9592d3e(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_3957d562841cea():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5201075__df8a5e523c._empty_0

def _copy_3957d562841cea(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3957d562841cea(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3957d562841cea(previous, value):
    return value

def _equal_3957d562841cea(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_079b759bc00ca6():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5201885__32950bc3c6._empty_0

def _copy_079b759bc00ca6(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_079b759bc00ca6(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_079b759bc00ca6(previous, value):
    return value

def _equal_079b759bc00ca6(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_62d872f5991d38():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5202250__14ad2b37af._empty_0

def _copy_62d872f5991d38(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_62d872f5991d38(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_62d872f5991d38(previous, value):
    return value

def _equal_62d872f5991d38(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b69b8a417fe4e4():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5202843__e9e49f0fe0._empty_0

def _copy_b69b8a417fe4e4(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b69b8a417fe4e4(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b69b8a417fe4e4(previous, value):
    return value

def _equal_b69b8a417fe4e4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_aee2eb1ff2abbc():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5204201__a279d6e819._empty_0

def _copy_aee2eb1ff2abbc(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_aee2eb1ff2abbc(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_aee2eb1ff2abbc(previous, value):
    return value

def _equal_aee2eb1ff2abbc(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_7ec6feef3a5e1d():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5235756__b726b2ed6a._empty_0

def _copy_7ec6feef3a5e1d(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_7ec6feef3a5e1d(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_7ec6feef3a5e1d(previous, value):
    return value

def _equal_7ec6feef3a5e1d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_e6989bc1fa1ff7():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5274673__9bbc759a96._empty_0

def _copy_e6989bc1fa1ff7(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_e6989bc1fa1ff7(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_e6989bc1fa1ff7(previous, value):
    return value

def _equal_e6989bc1fa1ff7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_2ce91b9d639e07():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5279631__7ddc399d49._empty_0

def _copy_2ce91b9d639e07(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_2ce91b9d639e07(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_2ce91b9d639e07(previous, value):
    return value

def _equal_2ce91b9d639e07(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c0c64e28bb07bb():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5295855__cf5f0c8526._empty_0

def _copy_c0c64e28bb07bb(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c0c64e28bb07bb(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c0c64e28bb07bb(previous, value):
    return value

def _equal_c0c64e28bb07bb(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_b4b63fa0c2eff2():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5341995__b6e9002e8d._empty_0

def _copy_b4b63fa0c2eff2(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b4b63fa0c2eff2(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_b4b63fa0c2eff2(previous, value):
    return value

def _equal_b4b63fa0c2eff2(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_eb4b06a7a7f414():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5350588__462fdf9262._empty_0

def _copy_eb4b06a7a7f414(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_eb4b06a7a7f414(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_eb4b06a7a7f414(previous, value):
    return value

def _equal_eb4b06a7a7f414(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_19b7abd0a4501f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5519652__0fc9f4bd03._empty_0

def _copy_19b7abd0a4501f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_19b7abd0a4501f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_19b7abd0a4501f(previous, value):
    return value

def _equal_19b7abd0a4501f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a723c5f51039a4():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5525178__f0de428ef8._empty_0

def _copy_a723c5f51039a4(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a723c5f51039a4(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a723c5f51039a4(previous, value):
    return value

def _equal_a723c5f51039a4(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_a6763ede563458():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5527155__04116b86b0._empty_0

def _copy_a6763ede563458(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a6763ede563458(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a6763ede563458(previous, value):
    return value

def _equal_a6763ede563458(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_68184e2747970f():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5564704__2d80bdfa9f._empty_0

def _copy_68184e2747970f(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_68184e2747970f(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_68184e2747970f(previous, value):
    return value

def _equal_68184e2747970f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_1a78946bc3c338():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5625327__a811bae133._empty_0

def _copy_1a78946bc3c338(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1a78946bc3c338(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1a78946bc3c338(previous, value):
    return value

def _equal_1a78946bc3c338(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_c3f99dece5bcec():
    return unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_5633689__e36934b5c1._empty_0

def _copy_c3f99dece5bcec(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_c3f99dece5bcec(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 1:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_c3f99dece5bcec(previous, value):
    return value

def _equal_c3f99dece5bcec(left, right):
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
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(1, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep))])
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
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_7bc36148b89082(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_33e0dd155dffea(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 1:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get())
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
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(4, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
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
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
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
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_eacdeeaa4d7191(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_1ace6f09ebc9cd():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])

def _copy_1ace6f09ebc9cd(value, deep=False):
    if value.tag == 0:
        return value
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(1, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(1, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(1, [_Cell(_copy_1bd9ae65f8908e(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(2, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(2, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(2, [_Cell(_copy_905f459f3fafa9(value.cells[0].get(), deep))])
    if value.tag == 3:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(3, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(3, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(3, [_Cell(_copy_46b0d2e63ed320(value.cells[0].get(), deep)), _Cell(_copy_d342069ceb08bf(value.cells[1].get(), deep)), _Cell(_copy_452b8c3d093bd0(value.cells[2].get(), deep))])
    if value.tag == 4:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(4, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(4, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(5, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(5, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_a80d49f985c1c7(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(6, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep)), _Cell(_copy_e18b50ad06c684(value.cells[1].get(), deep)), _Cell(_copy_46b0d2e63ed320(value.cells[2].get(), deep))])
    if value.tag == 7:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(7, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(7, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep))])
    if value.tag == 8:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(8, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(8, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 9:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(9, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(9, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(9, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep))])
    if value.tag == 10:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[1].get(), deep)), _Cell(_copy_67932d7c1927b7(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 11:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(11, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_a05c75e46417b9(value.cells[1].get(), deep)), _Cell(_copy_e18b50ad06c684(value.cells[2].get(), deep))])
    if value.tag == 12:
        return value
    if value.tag == 13:
        return value
    if value.tag == 14:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(14, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(14, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(14, [_Cell(_copy_4aea1976960181(value.cells[0].get(), deep))])
    if value.tag == 15:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(15, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_e18b50ad06c684(value.cells[3].get(), deep))])
    if value.tag == 16:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(16, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(16, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(16, [_Cell(_copy_44d6e5d0080af4(value.cells[0].get(), deep)), _Cell(_copy_250a8bfd9d5c88(value.cells[1].get(), deep)), _Cell(_copy_22dd1cf1a5b2a5(value.cells[2].get(), deep)), _Cell(_copy_141885695f4d02(value.cells[3].get(), deep)), _Cell(_copy_2bdf0ed13e6b6a(value.cells[4].get(), deep))])
    if value.tag == 17:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(17, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(17, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(17, [_Cell(_copy_4acaec457bb58c(value.cells[0].get(), deep))])
    if value.tag == 18:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(18, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(18, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(18, [_Cell(_copy_4acaec457bb58c(value.cells[0].get(), deep))])
    if value.tag == 19:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(19, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(19, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(19, [_Cell(_copy_631e6fde6912af(value.cells[0].get(), deep))])
    if value.tag == 20:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(20, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(20, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(20, [_Cell(_copy_631e6fde6912af(value.cells[0].get(), deep))])
    if value.tag == 21:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(21, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep))])
    if value.tag == 22:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(22, [_Cell(_copy_e18b50ad06c684(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_43a6d7c194d122(value.cells[2].get(), deep))])
    if value.tag == 23:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(23, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(23, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(23, [_Cell(_copy_451d3a8c73d109(value.cells[0].get(), deep))])
    if value.tag == 24:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(24, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(24, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(24, [_Cell(_copy_67932d7c1927b7(value.cells[0].get(), deep))])
    if value.tag == 25:
        return value
    if value.tag == 26:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(26, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(26, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(26, [_Cell(_copy_baaf38f7566282(value.cells[0].get(), deep))])
    if value.tag == 27:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(27, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(27, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(27, [_Cell(_copy_7a275096fb9243(value.cells[0].get(), deep))])
    if value.tag == 28:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(28, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(28, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(28, [_Cell(_copy_99a92d60bc4c6d(value.cells[0].get(), deep))])
    if value.tag == 29:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(29, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(29, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(29, [_Cell(_copy_f2e71558efdc79(value.cells[0].get(), deep))])
    if value.tag == 30:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(30, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(30, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(30, [_Cell(_copy_5b646f2aea9fae(value.cells[0].get(), deep)), _Cell(_copy_aa71d7ae512e0b(value.cells[1].get(), deep))])
    if value.tag == 31:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(31, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(31, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(31, [_Cell(_copy_72bad29bc66d72(value.cells[0].get(), deep))])
    if value.tag == 32:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(32, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(32, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(), payload[5].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(32, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[3].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[4].get(), deep)), _Cell(_copy_46b0d2e63ed320(value.cells[5].get(), deep))])
    if value.tag == 33:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(33, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(33, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(33, [_Cell(_copy_ca2e55fcf739f7(value.cells[0].get(), deep))])
    if value.tag == 34:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(34, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(34, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(34, [_Cell(_copy_4ed2114704cc5d(value.cells[0].get(), deep))])
    if value.tag == 35:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(35, [_Cell(_copy_4aea1976960181(value.cells[0].get(), deep)), _Cell(_copy_dd13e61ea76522(value.cells[1].get(), deep))])
    if value.tag == 36:
        return value
    if value.tag == 37:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1ace6f09ebc9cd(value, operands):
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
    retained = _copy_1ace6f09ebc9cd(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_1ace6f09ebc9cd(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_1bd9ae65f8908e(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_905f459f3fafa9(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_46b0d2e63ed320(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d342069ceb08bf(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_452b8c3d093bd0(previous.cells[2].value, values[2])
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
        previous.cells[0].value = _store_4acaec457bb58c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 18:
        previous.cells[0].value = _store_4acaec457bb58c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 19:
        previous.cells[0].value = _store_631e6fde6912af(previous.cells[0].value, values[0])
        return previous
    if value.tag == 20:
        previous.cells[0].value = _store_631e6fde6912af(previous.cells[0].value, values[0])
        return previous
    if value.tag == 21:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        return previous
    if value.tag == 22:
        previous.cells[0].value = _store_e18b50ad06c684(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_43a6d7c194d122(previous.cells[2].value, values[2])
        return previous
    if value.tag == 23:
        previous.cells[0].value = _store_451d3a8c73d109(previous.cells[0].value, values[0])
        return previous
    if value.tag == 24:
        previous.cells[0].value = _store_67932d7c1927b7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 25:
        return previous
    if value.tag == 26:
        previous.cells[0].value = _store_baaf38f7566282(previous.cells[0].value, values[0])
        return previous
    if value.tag == 27:
        previous.cells[0].value = _store_7a275096fb9243(previous.cells[0].value, values[0])
        return previous
    if value.tag == 28:
        previous.cells[0].value = _store_99a92d60bc4c6d(previous.cells[0].value, values[0])
        return previous
    if value.tag == 29:
        previous.cells[0].value = _store_f2e71558efdc79(previous.cells[0].value, values[0])
        return previous
    if value.tag == 30:
        previous.cells[0].value = _store_5b646f2aea9fae(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_aa71d7ae512e0b(previous.cells[1].value, values[1])
        return previous
    if value.tag == 31:
        previous.cells[0].value = _store_72bad29bc66d72(previous.cells[0].value, values[0])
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
        previous.cells[0].value = _store_ca2e55fcf739f7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 34:
        previous.cells[0].value = _store_4ed2114704cc5d(previous.cells[0].value, values[0])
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

def _equal_1ace6f09ebc9cd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_1bd9ae65f8908e(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_905f459f3fafa9(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_46b0d2e63ed320(left.cells[0].get(), right.cells[0].get()) and _equal_d342069ceb08bf(left.cells[1].get(), right.cells[1].get()) and _equal_452b8c3d093bd0(left.cells[2].get(), right.cells[2].get())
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
        return _equal_4acaec457bb58c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 18:
        return _equal_4acaec457bb58c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 19:
        return _equal_631e6fde6912af(left.cells[0].get(), right.cells[0].get())
    if left.tag == 20:
        return _equal_631e6fde6912af(left.cells[0].get(), right.cells[0].get())
    if left.tag == 21:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get())
    if left.tag == 22:
        return _equal_e18b50ad06c684(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_43a6d7c194d122(left.cells[2].get(), right.cells[2].get())
    if left.tag == 23:
        return _equal_451d3a8c73d109(left.cells[0].get(), right.cells[0].get())
    if left.tag == 24:
        return _equal_67932d7c1927b7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 25:
        return True
    if left.tag == 26:
        return _equal_baaf38f7566282(left.cells[0].get(), right.cells[0].get())
    if left.tag == 27:
        return _equal_7a275096fb9243(left.cells[0].get(), right.cells[0].get())
    if left.tag == 28:
        return _equal_99a92d60bc4c6d(left.cells[0].get(), right.cells[0].get())
    if left.tag == 29:
        return _equal_f2e71558efdc79(left.cells[0].get(), right.cells[0].get())
    if left.tag == 30:
        return _equal_5b646f2aea9fae(left.cells[0].get(), right.cells[0].get()) and _equal_aa71d7ae512e0b(left.cells[1].get(), right.cells[1].get())
    if left.tag == 31:
        return _equal_72bad29bc66d72(left.cells[0].get(), right.cells[0].get())
    if left.tag == 32:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_f1ca25e7a6e0a6(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_25eaeffadb79e2(left.cells[3].get(), right.cells[3].get()) and _equal_f1ca25e7a6e0a6(left.cells[4].get(), right.cells[4].get()) and _equal_46b0d2e63ed320(left.cells[5].get(), right.cells[5].get())
    if left.tag == 33:
        return _equal_ca2e55fcf739f7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 34:
        return _equal_4ed2114704cc5d(left.cells[0].get(), right.cells[0].get())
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

def _zero_b6f22133c8b834():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4549____53cb4a73b9._empty_0

def _copy_b6f22133c8b834(value, deep=False):
    if not deep:
        return value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4549____53cb4a73b9(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_b6f22133c8b834(value, operands):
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

def _store_b6f22133c8b834(previous, value):
    return value

def _equal_b6f22133c8b834(left, right):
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

def _zero_2b3c5710eadecf():
    return None

def _copy_2b3c5710eadecf(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_2b3c5710eadecf(previous, value):
    return value

def _equal_2b3c5710eadecf(left, right):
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

def _zero_721367278a26ba():
    return None

def _copy_721367278a26ba(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_721367278a26ba(previous, value):
    return value

def _equal_721367278a26ba(left, right):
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

def _zero_d2cb16dbf93003():
    return None

def _copy_d2cb16dbf93003(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_d2cb16dbf93003(previous, value):
    return value

def _equal_d2cb16dbf93003(left, right):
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
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_b8fe10dd8a1ed5(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_b8fe10dd8a1ed5(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_b8fe10dd8a1ed5(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_6bd9df5a0747fb():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_6bd9df5a0747fb(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_6bd9df5a0747fb(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_6bd9df5a0747fb(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_14e7b0106672e6():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_zero_c4c6dfa582008f(), _zero_46b0d2e63ed320())

def _copy_14e7b0106672e6(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_copy_c4c6dfa582008f(value._read(0), deep), _copy_46b0d2e63ed320(value._read(1), deep))

def _store_14e7b0106672e6(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_14e7b0106672e6(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_46b0d2e63ed320(left._read(1), right._read(1))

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

def _zero_d2570de331b3bc():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_zero_a75abdae52809b(), _zero_1b70f491f92c94(), _zero_e18b50ad06c684(), _zero_46b0d2e63ed320(), _zero_33e0dd155dffea(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_270df70fcdffa4(), _zero_64335ca40b48de(), _zero_a446f50c91a1a6(), _zero_a93c93cf73d69c())

def _copy_d2570de331b3bc(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_copy_a75abdae52809b(value._read(0), deep), _copy_1b70f491f92c94(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_46b0d2e63ed320(value._read(3), deep), _copy_33e0dd155dffea(value._read(4), deep), _copy_e18b50ad06c684(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_270df70fcdffa4(value._read(9), deep), _copy_64335ca40b48de(value._read(10), deep), _copy_a446f50c91a1a6(value._read(11), deep), _copy_a93c93cf73d69c(value._read(12), deep))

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
    previous._write(2, _store_e18b50ad06c684(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, _store_e18b50ad06c684(previous._peek(5), field5))
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_d2570de331b3bc(left, right):
    return _equal_a75abdae52809b(left._read(0), right._read(0)) and _equal_1b70f491f92c94(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_46b0d2e63ed320(left._read(3), right._read(3)) and _equal_33e0dd155dffea(left._read(4), right._read(4)) and _equal_e18b50ad06c684(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_270df70fcdffa4(left._read(9), right._read(9)) and _equal_64335ca40b48de(left._read(10), right._read(10)) and _equal_a446f50c91a1a6(left._read(11), right._read(11)) and _equal_a93c93cf73d69c(left._read(12), right._read(12))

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

def _zero_5e3fb94ff56837():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14078____93d06fd756(_zero_46b0d2e63ed320(), _zero_46b0d2e63ed320(), _zero_d342069ceb08bf(), _zero_cf47aa713f0633())

def _copy_5e3fb94ff56837(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14078____93d06fd756(_copy_46b0d2e63ed320(value._read(0), deep), _copy_46b0d2e63ed320(value._read(1), deep), _copy_d342069ceb08bf(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_5e3fb94ff56837(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14078____93d06fd756):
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

def _equal_5e3fb94ff56837(left, right):
    return _equal_46b0d2e63ed320(left._read(0), right._read(0)) and _equal_46b0d2e63ed320(left._read(1), right._read(1)) and _equal_d342069ceb08bf(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_ec101e4cbbdc37():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9708____6b0e1dd7ec(_zero_c4c6dfa582008f(), _zero_145470c8a2decb(), _zero_4aea1976960181(), _zero_25eaeffadb79e2())

def _copy_ec101e4cbbdc37(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9708____6b0e1dd7ec(_copy_c4c6dfa582008f(value._read(0), deep), _copy_145470c8a2decb(value._read(1), deep), _copy_4aea1976960181(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_ec101e4cbbdc37(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9708____6b0e1dd7ec):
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

def _equal_ec101e4cbbdc37(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_145470c8a2decb(left._read(1), right._read(1)) and _equal_4aea1976960181(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_7285cdf402c46f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9200____337aa4a3ba(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_7285cdf402c46f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9200____337aa4a3ba(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_7285cdf402c46f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9200____337aa4a3ba):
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

def _equal_7285cdf402c46f(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_a85c99467b76e3():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10420__18922dac19(_zero_e18b50ad06c684(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_a85c99467b76e3(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10420__18922dac19(_copy_e18b50ad06c684(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_a85c99467b76e3(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10420__18922dac19):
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

def _equal_a85c99467b76e3(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_2d9192105489d0():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8662____5ac272ac78(_zero_be596f1864d39b(), _zero_e18b50ad06c684())

def _copy_2d9192105489d0(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8662____5ac272ac78(_copy_be596f1864d39b(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep))

def _store_2d9192105489d0(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8662____5ac272ac78):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_e18b50ad06c684(previous._peek(1), field1))
    return previous

def _equal_2d9192105489d0(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1))

def _zero_825627fbc47890():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8919____196a069bb7(_zero_4ed2114704cc5d(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_825627fbc47890(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8919____196a069bb7(_copy_4ed2114704cc5d(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_825627fbc47890(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8919____196a069bb7):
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

def _equal_825627fbc47890(left, right):
    return _equal_4ed2114704cc5d(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_a5695dfee054da():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9325____f45c417a22(_zero_cf47aa713f0633())

def _copy_a5695dfee054da(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9325____f45c417a22(_copy_cf47aa713f0633(value._read(0), deep))

def _store_a5695dfee054da(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9325____f45c417a22):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_a5695dfee054da(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_f08ea59df998bb():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13396____e036c8a757(_zero_e18b50ad06c684(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_f08ea59df998bb(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13396____e036c8a757(_copy_e18b50ad06c684(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_f08ea59df998bb(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13396____e036c8a757):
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

def _equal_f08ea59df998bb(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_9d360ea23134c9():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10607____bd8a332d70(_zero_e18b50ad06c684(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_e18b50ad06c684())

def _copy_9d360ea23134c9(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10607____bd8a332d70(_copy_e18b50ad06c684(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep))

def _store_9d360ea23134c9(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10607____bd8a332d70):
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

def _equal_9d360ea23134c9(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3))

def _zero_e46ab371522255():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(_zero_d2cb16dbf93003())

def _copy_e46ab371522255(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(_copy_d2cb16dbf93003(value._read(0), deep))

def _store_e46ab371522255(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_e46ab371522255(left, right):
    return _equal_d2cb16dbf93003(left._read(0), right._read(0))

def _zero_8cb4b6e48b9028():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10317____3603b642a6(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2())

def _copy_8cb4b6e48b9028(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10317____3603b642a6(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_8cb4b6e48b9028(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10317____3603b642a6):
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

def _equal_8cb4b6e48b9028(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_a0749936bd419e():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19541____6b4a0e0050(_zero_f1ca25e7a6e0a6(), _zero_a6c453af4b1e8d())

def _copy_a0749936bd419e(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19541____6b4a0e0050(_copy_f1ca25e7a6e0a6(value._read(0), deep), _copy_a6c453af4b1e8d(value._read(1), deep))

def _store_a0749936bd419e(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19541____6b4a0e0050):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_a0749936bd419e(left, right):
    return _equal_f1ca25e7a6e0a6(left._read(0), right._read(0)) and _equal_a6c453af4b1e8d(left._read(1), right._read(1))

def _zero_97bfacd9c7f8dc():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9602___3f12e36ee5(_zero_c4c6dfa582008f(), _zero_145470c8a2decb(), _zero_9ac46bd487e389())

def _copy_97bfacd9c7f8dc(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9602___3f12e36ee5(_copy_c4c6dfa582008f(value._read(0), deep), _copy_145470c8a2decb(value._read(1), deep), _copy_9ac46bd487e389(value._read(2), deep))

def _store_97bfacd9c7f8dc(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9602___3f12e36ee5):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_97bfacd9c7f8dc(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_145470c8a2decb(left._read(1), right._read(1)) and _equal_9ac46bd487e389(left._read(2), right._read(2))

def _zero_e924c50606b8c7():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_4781b24a3de6d9(), _zero_b6f22133c8b834(), _zero_1ace6f09ebc9cd(), _zero_e18b50ad06c684(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_f1ca25e7a6e0a6(), _zero_46b0d2e63ed320())

def _copy_e924c50606b8c7(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_copy_e18b50ad06c684(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_4781b24a3de6d9(value._read(3), deep), _copy_b6f22133c8b834(value._read(4), deep), _copy_1ace6f09ebc9cd(value._read(5), deep), _copy_e18b50ad06c684(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep), _copy_c4c6dfa582008f(value._read(10), deep), _copy_f1ca25e7a6e0a6(value._read(11), deep), _copy_46b0d2e63ed320(value._read(12), deep))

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
    previous._write(0, _store_e18b50ad06c684(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_b6f22133c8b834(previous._peek(4), field4))
    previous._write(5, _store_1ace6f09ebc9cd(previous._peek(5), field5))
    previous._write(6, _store_e18b50ad06c684(previous._peek(6), field6))
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_e924c50606b8c7(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_4781b24a3de6d9(left._read(3), right._read(3)) and _equal_b6f22133c8b834(left._read(4), right._read(4)) and _equal_1ace6f09ebc9cd(left._read(5), right._read(5)) and _equal_e18b50ad06c684(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9)) and _equal_c4c6dfa582008f(left._read(10), right._read(10)) and _equal_f1ca25e7a6e0a6(left._read(11), right._read(11)) and _equal_46b0d2e63ed320(left._read(12), right._read(12))

def _zero_c855aeba0bff64():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10015____719ca58848(_zero_cf47aa713f0633(), _zero_e18b50ad06c684(), _zero_f2f00db82a41ab(), _zero_f2f00db82a41ab(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633())

def _copy_c855aeba0bff64(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10015____719ca58848(_copy_cf47aa713f0633(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_f2f00db82a41ab(value._read(2), deep), _copy_f2f00db82a41ab(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep))

def _store_c855aeba0bff64(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10015____719ca58848):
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

def _equal_c855aeba0bff64(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_f2f00db82a41ab(left._read(2), right._read(2)) and _equal_f2f00db82a41ab(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5))

def _zero_7bfaa343a7e5ab():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9371____cfcf1aebdf(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_7bfaa343a7e5ab(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9371____cfcf1aebdf(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_7bfaa343a7e5ab(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9371____cfcf1aebdf):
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

def _equal_7bfaa343a7e5ab(left, right):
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

def _zero_bd79e1236ac8b4():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_288210____106aa66cb8(_zero_472e7f17ffd688(), _zero_9490195b316401())

def _copy_bd79e1236ac8b4(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_288210____106aa66cb8(_copy_472e7f17ffd688(value._read(0), deep), _copy_9490195b316401(value._read(1), deep))

def _store_bd79e1236ac8b4(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_288210____106aa66cb8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_bd79e1236ac8b4(left, right):
    return _equal_472e7f17ffd688(left._read(0), right._read(0)) and _equal_9490195b316401(left._read(1), right._read(1))

def _zero_d5eaa0e87e7956():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(_zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_e18b50ad06c684(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_d5eaa0e87e7956(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(_copy_e18b50ad06c684(value._read(0), deep), _copy_e18b50ad06c684(value._read(1), deep), _copy_e18b50ad06c684(value._read(2), deep), _copy_e18b50ad06c684(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_d5eaa0e87e7956(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2):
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

def _equal_d5eaa0e87e7956(left, right):
    return _equal_e18b50ad06c684(left._read(0), right._read(0)) and _equal_e18b50ad06c684(left._read(1), right._read(1)) and _equal_e18b50ad06c684(left._read(2), right._read(2)) and _equal_e18b50ad06c684(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_72a745c23cf26e():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13703____498ad43f7a(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6())

def _copy_72a745c23cf26e(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13703____498ad43f7a(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_f1ca25e7a6e0a6(value._read(5), deep))

def _store_72a745c23cf26e(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13703____498ad43f7a):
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

def _equal_72a745c23cf26e(left, right):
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

def _zero_4acaec457bb58c():
    return None

def _copy_4acaec457bb58c(value, deep=False):
    return value

def _store_4acaec457bb58c(previous, value):
    return value

def _equal_4acaec457bb58c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3960decd0af4f3():
    return None

def _copy_3960decd0af4f3(value, deep=False):
    return value

def _store_3960decd0af4f3(previous, value):
    return value

def _equal_3960decd0af4f3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_452b8c3d093bd0():
    return None

def _copy_452b8c3d093bd0(value, deep=False):
    return value

def _store_452b8c3d093bd0(previous, value):
    return value

def _equal_452b8c3d093bd0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7a275096fb9243():
    return None

def _copy_7a275096fb9243(value, deep=False):
    return value

def _store_7a275096fb9243(previous, value):
    return value

def _equal_7a275096fb9243(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_4ed2114704cc5d():
    return None

def _copy_4ed2114704cc5d(value, deep=False):
    return value

def _store_4ed2114704cc5d(previous, value):
    return value

def _equal_4ed2114704cc5d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ca2e55fcf739f7():
    return None

def _copy_ca2e55fcf739f7(value, deep=False):
    return value

def _store_ca2e55fcf739f7(previous, value):
    return value

def _equal_ca2e55fcf739f7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_905f459f3fafa9():
    return None

def _copy_905f459f3fafa9(value, deep=False):
    return value

def _store_905f459f3fafa9(previous, value):
    return value

def _equal_905f459f3fafa9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f2e71558efdc79():
    return None

def _copy_f2e71558efdc79(value, deep=False):
    return value

def _store_f2e71558efdc79(previous, value):
    return value

def _equal_f2e71558efdc79(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_99a92d60bc4c6d():
    return None

def _copy_99a92d60bc4c6d(value, deep=False):
    return value

def _store_99a92d60bc4c6d(previous, value):
    return value

def _equal_99a92d60bc4c6d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a75abdae52809b():
    return None

def _copy_a75abdae52809b(value, deep=False):
    return value

def _store_a75abdae52809b(previous, value):
    return value

def _equal_a75abdae52809b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_baaf38f7566282():
    return None

def _copy_baaf38f7566282(value, deep=False):
    return value

def _store_baaf38f7566282(previous, value):
    return value

def _equal_baaf38f7566282(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_aa71d7ae512e0b():
    return None

def _copy_aa71d7ae512e0b(value, deep=False):
    return value

def _store_aa71d7ae512e0b(previous, value):
    return value

def _equal_aa71d7ae512e0b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_cf5f0661af58f8():
    return None

def _copy_cf5f0661af58f8(value, deep=False):
    return value

def _store_cf5f0661af58f8(previous, value):
    return value

def _equal_cf5f0661af58f8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_de879ed23c0f1c():
    return None

def _copy_de879ed23c0f1c(value, deep=False):
    return value

def _store_de879ed23c0f1c(previous, value):
    return value

def _equal_de879ed23c0f1c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_451d3a8c73d109():
    return None

def _copy_451d3a8c73d109(value, deep=False):
    return value

def _store_451d3a8c73d109(previous, value):
    return value

def _equal_451d3a8c73d109(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1bd9ae65f8908e():
    return None

def _copy_1bd9ae65f8908e(value, deep=False):
    return value

def _store_1bd9ae65f8908e(previous, value):
    return value

def _equal_1bd9ae65f8908e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6452d6f697a666():
    return None

def _copy_6452d6f697a666(value, deep=False):
    return value

def _store_6452d6f697a666(previous, value):
    return value

def _equal_6452d6f697a666(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_631e6fde6912af():
    return None

def _copy_631e6fde6912af(value, deep=False):
    return value

def _store_631e6fde6912af(previous, value):
    return value

def _equal_631e6fde6912af(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fdd7f02e78e099():
    return None

def _copy_fdd7f02e78e099(value, deep=False):
    return value

def _store_fdd7f02e78e099(previous, value):
    return value

def _equal_fdd7f02e78e099(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_43a6d7c194d122():
    return None

def _copy_43a6d7c194d122(value, deep=False):
    return value

def _store_43a6d7c194d122(previous, value):
    return value

def _equal_43a6d7c194d122(left, right):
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

def _zero_a93c93cf73d69c():
    return None

def _copy_a93c93cf73d69c(value, deep=False):
    return value

def _store_a93c93cf73d69c(previous, value):
    return value

def _equal_a93c93cf73d69c(left, right):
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

def _zero_72bad29bc66d72():
    return None

def _copy_72bad29bc66d72(value, deep=False):
    return value

def _store_72bad29bc66d72(previous, value):
    return value

def _equal_72bad29bc66d72(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5b646f2aea9fae():
    return None

def _copy_5b646f2aea9fae(value, deep=False):
    return value

def _store_5b646f2aea9fae(previous, value):
    return value

def _equal_5b646f2aea9fae(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_4781b24a3de6d9():
    return None

def _copy_4781b24a3de6d9(value, deep=False):
    return value

def _store_4781b24a3de6d9(previous, value):
    return value

def _equal_4781b24a3de6d9(left, right):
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

def _zero_ca9b03236a6da7():
    return _Vector([], 0)

def _copy_ca9b03236a6da7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_2b3c5710eadecf(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ca9b03236a6da7(previous, value):
    return value

def _equal_ca9b03236a6da7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_2b3c5710eadecf(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_cc8a1a8f1a8548():
    return _Vector([], 0)

def _copy_cc8a1a8f1a8548(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_3960decd0af4f3(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_cc8a1a8f1a8548(previous, value):
    return value

def _equal_cc8a1a8f1a8548(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_3960decd0af4f3(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_b0728c91105803():
    return _Vector([], 0)

def _copy_b0728c91105803(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_cf5f0661af58f8(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_b0728c91105803(previous, value):
    return value

def _equal_b0728c91105803(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_cf5f0661af58f8(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a283b9e6c38889():
    return _Vector([], 0)

def _copy_a283b9e6c38889(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_fdd7f02e78e099(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a283b9e6c38889(previous, value):
    return value

def _equal_a283b9e6c38889(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_fdd7f02e78e099(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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
