# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
        local_t2p_l127_ca7e0756c7_1 = local_t2p_l127_ca7e0756c7_1._value if not local_t2p_l127_ca7e0756c7_1._state else local_t2p_l127_ca7e0756c7_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7, unit_73fb79184e9a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7 = True
    try:
        value_4 = local_t2p_l126_a538c967b7_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l127_ca7e0756c7_1
        value_7 = unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9"
    if not _by_value:
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9 = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", True, True)
        local_t2p_l138_ca7e7b6362_3 = value_3
        value_5 = local_t2p_l137_81d478ef98_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "options", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "group", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            value_9 = False
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
            return value_10
        else:
            pass
        value_11 = local_t2p_l138_ca7e7b6362_3
        value_12 = local_t2p_l137_81d478ef98_1
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        local_t2p_l139_5521bc3a57_13 = True
        while True:
            value_15 = local_t2p_l139_5521bc3a57_13
            value_16 = value_15
            if not value_15:
                value_17 = local_t2p_l138_ca7e7b6362_3
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
                value_16 = value_19
            value_20 = value_16
            if not value_20:
                break
            try:
                local_t2p_l139_5521bc3a57_13 = False
                value_21 = local_t2p_l137_81d478ef98_1
                local_t2p_l140_e536a2cffc_21 = value_21
                value_23 = local_t2p_l140_e536a2cffc_21
                value_24 = "_resolveDisabled"
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
                local_t2p_l141_870182163f_26 = value_26
                value_28 = local_t2p_l140_e536a2cffc_21
                value_29 = local_t2p_l141_870182163f_26
                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
                local_t2p_l142_7614050236_30 = value_30
                value_32 = local_t2p_l142_7614050236_30
                value_33 = local_t2p_l140_e536a2cffc_21
                value_34 = local_t2p_l141_870182163f_26
                value_35 = local_t2p_l138_ca7e7b6362_3
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "options", True)
                value_38 = _Cell(value_37)
                value_39 = _Vector([value_38], 1)
                local_t2p_l143_6d81c35155_39 = _Cell(value_39)
                value_41 = local_t2p_l143_6d81c35155_39
                value_42 = value_41
                value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_42, True)
                value_44 = value_43
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
                if value_45:
                    value_46 = True
                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                    return value_47
                else:
                    pass
                value_48 = local_t2p_l138_ca7e7b6362_3
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "parent", True)
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "ctx", True)
                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "fiber", True)
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "entry", True)
                local_t2p_l144_afba9a0f90_53 = value_53
                value_55 = local_t2p_l138_ca7e7b6362_3
                value_56 = local_t2p_l144_afba9a0f90_53
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_55, value_56, True)
                value_58 = local_t2p_l144_afba9a0f90_53
                value_59 = value_58
                value_60 = value_59
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_61 = False
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
        return value_62
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_63
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1705f765ec = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_1705f765ec(state, local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_1705f765ec"
    if not _by_value:
        local_t2p_l335_a902c26e78_0 = local_t2p_l335_a902c26e78_0._value if not local_t2p_l335_a902c26e78_0._state else local_t2p_l335_a902c26e78_0.get()
        local_t2p_l336_38fbb941ca_1 = local_t2p_l336_38fbb941ca_1._value if not local_t2p_l336_38fbb941ca_1._state else local_t2p_l336_38fbb941ca_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1705f765ec, unit_5050791fda55, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1705f765ec:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1705f765ec = True
    try:
        value_3 = local_t2p_l336_38fbb941ca_1
        value_4 = local_t2p_l336_38fbb941ca_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "pending_5658", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "length", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        local_t2p_l337_e2a8cb9c5b_10 = value_10
        value_12 = local_t2p_l337_e2a8cb9c5b_10
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = local_t2p_l336_38fbb941ca_1
            value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_15, "force_4613", True)
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
            value_18 = not (value_17)
            value_19 = value_18
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
            value_14 = value_20
        else:
            value_21 = local_t2p_l337_e2a8cb9c5b_10
            value_14 = value_21
        value_22 = value_14
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_22, True)
        value_24 = local_t2p_l336_38fbb941ca_1
        value_25 = local_t2p_l335_a902c26e78_0
        value_26 = _Cell(value_25)
        def value_27(capture0):
            def invoke(argument1):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_3006971a73(state, capture0, _Cell(argument1))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _Cell(value_28)
                return value_27(value_29)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_3006971a73, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_3006971a73), (state, capture0,))
        value_30 = value_27(value_26)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f7f51df8f6 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f7f51df8f6(state, local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f7f51df8f6"
    if not _by_value:
        local_t2p_l368_362cc58a57_0 = local_t2p_l368_362cc58a57_0._value if not local_t2p_l368_362cc58a57_0._state else local_t2p_l368_362cc58a57_0.get()
        local_t2p_l369_94f30f14f9_1 = local_t2p_l369_94f30f14f9_1._value if not local_t2p_l369_94f30f14f9_1._state else local_t2p_l369_94f30f14f9_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f7f51df8f6, unit_a28d0c353178, unit_fab99a42d54c
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f7f51df8f6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f7f51df8f6 = True
    try:
        value_3 = local_t2p_l369_94f30f14f9_1
        value_4 = local_t2p_l369_94f30f14f9_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "changes_5057", value_5, True)
        value_7 = local_t2p_l369_94f30f14f9_1
        value_8 = local_t2p_l368_362cc58a57_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7(state, local_t2p_l424_7b20a309d4_0, local_t2p_l425_ecf64a3b95_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7"
    if not _by_value:
        local_t2p_l424_7b20a309d4_0 = local_t2p_l424_7b20a309d4_0._value if not local_t2p_l424_7b20a309d4_0._state else local_t2p_l424_7b20a309d4_0.get()
        local_t2p_l425_ecf64a3b95_1 = local_t2p_l425_ecf64a3b95_1._value if not local_t2p_l425_ecf64a3b95_1._state else local_t2p_l425_ecf64a3b95_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7, unit_a28d0c353178, unit_fab99a42d54c
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7 = True
    try:
        value_3 = local_t2p_l425_ecf64a3b95_1
        value_4 = local_t2p_l424_7b20a309d4_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a(state, local_t2p_l428_bb839307d8_0, local_t2p_l429_566fb868c4_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a"
    if not _by_value:
        local_t2p_l428_bb839307d8_0 = local_t2p_l428_bb839307d8_0._value if not local_t2p_l428_bb839307d8_0._state else local_t2p_l428_bb839307d8_0.get()
        local_t2p_l429_566fb868c4_1 = local_t2p_l429_566fb868c4_1._value if not local_t2p_l429_566fb868c4_1._state else local_t2p_l429_566fb868c4_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a, unit_a28d0c353178, unit_a3f5c78ce292, unit_fab99a42d54c
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a = True
    try:
        value_3 = local_t2p_l429_566fb868c4_1
        value_4 = local_t2p_l429_566fb868c4_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "disabled", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l429_566fb868c4_1
        value_9 = local_t2p_l428_bb839307d8_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_15a3e8e309 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_15a3e8e309(state, local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_15a3e8e309"
    if not _by_value:
        local_t2p_l452_bb5b1c697e_0 = local_t2p_l452_bb5b1c697e_0._value if not local_t2p_l452_bb5b1c697e_0._state else local_t2p_l452_bb5b1c697e_0.get()
        local_t2p_l453_89415d9cf4_1 = local_t2p_l453_89415d9cf4_1._value if not local_t2p_l453_89415d9cf4_1._state else local_t2p_l453_89415d9cf4_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_15a3e8e309, unit_28da8ff7f522, unit_61a42b034eaa, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_15a3e8e309:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_e as unit_28da8ff7f522
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_15a3e8e309 = True
    try:
        value_3 = local_t2p_l453_89415d9cf4_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l453_89415d9cf4_1
            value_7 = local_t2p_l452_bb5b1c697e_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_c3858c96d9(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_c3858c96d9, invoke, clone, state._function_code(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_c3858c96d9), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l453_89415d9cf4_1
            value_15 = local_t2p_l452_bb5b1c697e_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_b969caf13f(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_b969caf13f, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_b969caf13f), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_accff15084 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_accff15084(state, local_t2p_l469_aa49a37ac2_0, local_t2p_l470_0dc2b312c2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_accff15084"
    if not _by_value:
        local_t2p_l469_aa49a37ac2_0 = local_t2p_l469_aa49a37ac2_0._value if not local_t2p_l469_aa49a37ac2_0._state else local_t2p_l469_aa49a37ac2_0.get()
        local_t2p_l470_0dc2b312c2_1 = local_t2p_l470_0dc2b312c2_1._value if not local_t2p_l470_0dc2b312c2_1._state else local_t2p_l470_0dc2b312c2_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_accff15084, unit_8f2114b967b5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_accff15084:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_accff15084 = True
    try:
        value_3 = local_t2p_l470_0dc2b312c2_1
        value_4 = local_t2p_l470_0dc2b312c2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:4613:4626:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l470_0dc2b312c2_1
        value_8 = local_t2p_l469_aa49a37ac2_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_1bb449bc22(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_1bb449bc22, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_1bb449bc22), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4d1a789604 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_4d1a789604(state, local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_4d1a789604"
    if not _by_value:
        local_t2p_l479_05409d6a8c_0 = local_t2p_l479_05409d6a8c_0._value if not local_t2p_l479_05409d6a8c_0._state else local_t2p_l479_05409d6a8c_0.get()
        local_t2p_l480_3616a0eccc_1 = local_t2p_l480_3616a0eccc_1._value if not local_t2p_l480_3616a0eccc_1._state else local_t2p_l480_3616a0eccc_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4d1a789604, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4d1a789604:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4d1a789604 = True
    try:
        value_3 = local_t2p_l480_3616a0eccc_1
        value_4 = local_t2p_l480_3616a0eccc_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "options_4565", value_5, True)
        value_7 = local_t2p_l480_3616a0eccc_1
        value_8 = local_t2p_l479_05409d6a8c_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_2fa875b5d1(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_2fa875b5d1, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_2fa875b5d1), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_580d8bd8c5 = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_580d8bd8c5(state, local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1, local_t2p_l490_58e23165ad_2, local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l493_fa8f39ed4f_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_580d8bd8c5"
    if not _by_value:
        local_t2p_l492_e3178678e3_4 = local_t2p_l492_e3178678e3_4._value if not local_t2p_l492_e3178678e3_4._state else local_t2p_l492_e3178678e3_4.get()
        local_t2p_l493_fa8f39ed4f_5 = local_t2p_l493_fa8f39ed4f_5._value if not local_t2p_l493_fa8f39ed4f_5._state else local_t2p_l493_fa8f39ed4f_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_580d8bd8c5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_580d8bd8c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_580d8bd8c5 = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l494_ab787e6efb_7 = value_7
        value_9 = local_t2p_l494_ab787e6efb_7
        value_10 = "get"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l495_67f356c5ec_12 = value_12
        value_14 = local_t2p_l494_ab787e6efb_7
        value_15 = local_t2p_l495_67f356c5ec_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l496_5b2a6fdfe1_16 = value_16
        value_18 = local_t2p_l496_5b2a6fdfe1_16
        value_19 = local_t2p_l494_ab787e6efb_7
        value_20 = local_t2p_l495_67f356c5ec_12
        value_21 = local_t2p_l492_e3178678e3_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l493_fa8f39ed4f_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l497_ae6655a79d_25 = _Cell(value_25)
        value_27 = local_t2p_l497_ae6655a79d_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_242479cf8f = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_242479cf8f(state, local_t2p_l626_61cc1c48af_0, local_t2p_l627_ec02110cf1_1, local_t2p_l628_7e537a3793_2, local_t2p_l629_84820646ce_3, local_t2p_l630_3cf3c6f06c_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_242479cf8f"
    if not _by_value:
        local_t2p_l630_3cf3c6f06c_4 = local_t2p_l630_3cf3c6f06c_4._value if not local_t2p_l630_3cf3c6f06c_4._state else local_t2p_l630_3cf3c6f06c_4.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_242479cf8f, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_242479cf8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_242479cf8f = True
    try:
        value_6 = local_t2p_l630_3cf3c6f06c_4
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_6, True)
        local_t2p_l631_a651988f89_7 = value_7
        value_9 = local_t2p_l631_a651988f89_7
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "message", True)
        local_t2p_l632_8be0073996_10 = value_10
        value_12 = local_t2p_l631_a651988f89_7
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "path", True)
        local_t2p_l633_e0a42c7c9f_13 = value_13
        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l634_a026369f9e_15 = value_15
        value_17 = local_t2p_l634_a026369f9e_15
        value_18 = local_t2p_l632_8be0073996_10
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "message", value_18, True)
        value_20 = local_t2p_l634_a026369f9e_15
        value_21 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_21, "ValidationError", "ValidationError", True)
        local_t2p_l635_82f0ee5a18_22 = value_22
        value_24 = local_t2p_l635_82f0ee5a18_22
        value_25 = "normalizePath"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_24, value_26, True)
        local_t2p_l636_6650c94c34_27 = value_27
        value_29 = local_t2p_l635_82f0ee5a18_22
        value_30 = local_t2p_l636_6650c94c34_27
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_29, value_30, True)
        local_t2p_l637_47b830c661_31 = value_31
        value_33 = local_t2p_l637_47b830c661_31
        value_34 = local_t2p_l635_82f0ee5a18_22
        value_35 = local_t2p_l636_6650c94c34_27
        value_36 = local_t2p_l633_e0a42c7c9f_13
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_37], 1)
        local_t2p_l638_6444e06f1d_38 = _Cell(value_38)
        value_40 = local_t2p_l638_6444e06f1d_38
        value_41 = value_40
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_34, value_35, value_41, True)
        value_43 = value_42
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "path", value_43, True)
        value_45 = local_t2p_l634_a026369f9e_15
        value_46 = value_45
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_983ab8fe95 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_983ab8fe95(state, local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2, local_t2p_l658_63d3135f75_3, local_t2p_l659_baca5b472a_4, local_t2p_l660_4f8a1c8e3f_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_983ab8fe95"
    if not _by_value:
        local_t2p_l655_353af15445_0 = local_t2p_l655_353af15445_0._value if not local_t2p_l655_353af15445_0._state else local_t2p_l655_353af15445_0.get()
        local_t2p_l656_cd98ff9fb5_1 = local_t2p_l656_cd98ff9fb5_1._value if not local_t2p_l656_cd98ff9fb5_1._state else local_t2p_l656_cd98ff9fb5_1.get()
        local_t2p_l657_7d4f4a1a81_2 = local_t2p_l657_7d4f4a1a81_2._value if not local_t2p_l657_7d4f4a1a81_2._state else local_t2p_l657_7d4f4a1a81_2.get()
        local_t2p_l658_63d3135f75_3 = local_t2p_l658_63d3135f75_3._value if not local_t2p_l658_63d3135f75_3._state else local_t2p_l658_63d3135f75_3.get()
        local_t2p_l660_4f8a1c8e3f_5 = local_t2p_l660_4f8a1c8e3f_5._value if not local_t2p_l660_4f8a1c8e3f_5._state else local_t2p_l660_4f8a1c8e3f_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_983ab8fe95, unit_2ba5cc3acfc5, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_983ab8fe95:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_983ab8fe95 = True
    try:
        value_7 = local_t2p_l655_353af15445_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l656_cd98ff9fb5_1
        value_10 = local_t2p_l660_4f8a1c8e3f_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l657_7d4f4a1a81_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l658_63d3135f75_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l660_4f8a1c8e3f_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_fn_a04a76ed78(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4(state, local_t2p_l728_caa1846780_0, local_t2p_l729_b24802e782_1, local_t2p_l730_a369769739_2, local_t2p_l731_e461b371ea_3, local_t2p_l732_e28acc78b3_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4"
    if not _by_value:
        local_t2p_l728_caa1846780_0 = local_t2p_l728_caa1846780_0._value if not local_t2p_l728_caa1846780_0._state else local_t2p_l728_caa1846780_0.get()
        local_t2p_l729_b24802e782_1 = local_t2p_l729_b24802e782_1._value if not local_t2p_l729_b24802e782_1._state else local_t2p_l729_b24802e782_1.get()
        local_t2p_l730_a369769739_2 = local_t2p_l730_a369769739_2._value if not local_t2p_l730_a369769739_2._state else local_t2p_l730_a369769739_2.get()
        local_t2p_l732_e28acc78b3_4 = local_t2p_l732_e28acc78b3_4._value if not local_t2p_l732_e28acc78b3_4._state else local_t2p_l732_e28acc78b3_4.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4, unit_73fb79184e9a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4 = True
    try:
        value_6 = local_t2p_l728_caa1846780_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l732_e28acc78b3_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l729_b24802e782_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l730_a369769739_2
        value_13 = _Cell(value_12)
        value_14 = unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_fn_6ce67c5d2d(state, value_7, value_9, value_11, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dc79d6318f = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_dc79d6318f(state, local_t2p_l797_4bfa0013d6_0, local_t2p_l798_4cfe301086_1, local_t2p_l799_63244c57b8_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_dc79d6318f"
    if not _by_value:
        local_t2p_l797_4bfa0013d6_0 = local_t2p_l797_4bfa0013d6_0._value if not local_t2p_l797_4bfa0013d6_0._state else local_t2p_l797_4bfa0013d6_0.get()
        local_t2p_l798_4cfe301086_1 = local_t2p_l798_4cfe301086_1._value if not local_t2p_l798_4cfe301086_1._state else local_t2p_l798_4cfe301086_1.get()
        local_t2p_l799_63244c57b8_2 = local_t2p_l799_63244c57b8_2._value if not local_t2p_l799_63244c57b8_2._state else local_t2p_l799_63244c57b8_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dc79d6318f, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dc79d6318f:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dc79d6318f = True
    try:
        value_4 = local_t2p_l798_4cfe301086_1
        value_5 = local_t2p_l799_63244c57b8_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l800_01416cdfca_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l800_01416cdfca_6
                value_11 = local_t2p_l797_4bfa0013d6_0
                value_12 = _Cell(value_11)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_87b5765895(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0._value if not capture0._state else capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_87b5765895, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_87b5765895), (state, capture0,))
                value_16 = value_13(value_12)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_10, value_16, True)
                raise _Return(value_17)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l801_04995216b3_17 = _Cell(value_9.value)
                    value_19 = local_t2p_l800_01416cdfca_6
                    value_20 = local_t2p_l801_04995216b3_17._value if not local_t2p_l801_04995216b3_17._state else local_t2p_l801_04995216b3_17.get()
                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_19, value_20, True)
                    value_22 = local_t2p_l800_01416cdfca_6
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_22, True)
                    raise _Return(value_23)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6cb92ff062 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_6cb92ff062(state, local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_6cb92ff062"
    if not _by_value:
        local_t2p_l804_35ac0914a3_0 = local_t2p_l804_35ac0914a3_0._value if not local_t2p_l804_35ac0914a3_0._state else local_t2p_l804_35ac0914a3_0.get()
        local_t2p_l805_7b21692dbc_1 = local_t2p_l805_7b21692dbc_1._value if not local_t2p_l805_7b21692dbc_1._state else local_t2p_l805_7b21692dbc_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6cb92ff062, unit_4510969f2f81, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6cb92ff062:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6cb92ff062 = True
    try:
        value_3 = local_t2p_l805_7b21692dbc_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l806_16615175a1_4 = value_4
        value_6 = "moduleNamespace"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l807_11a7516021_7 = value_7
        value_9 = local_t2p_l805_7b21692dbc_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "moduleNamespace_9633", True)
        local_t2p_l808_fcfd6368a8_10 = value_10
        value_12 = local_t2p_l806_16615175a1_4
        value_13 = local_t2p_l807_11a7516021_7
        value_14 = local_t2p_l808_fcfd6368a8_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l808_fcfd6368a8_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l805_7b21692dbc_1
        value_20 = local_t2p_l804_35ac0914a3_0
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1):
                return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_0112ad7ddd(state, capture0, _Cell(argument1))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                return value_22(value_24)
            return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_0112ad7ddd, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_0112ad7ddd), (state, capture0,))
        value_25 = value_22(value_21)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c25ca2772 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_0c25ca2772(state, local_t2p_l851_e0ba5d4a20_0, local_t2p_l852_424eb2d74c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_0c25ca2772"
    if not _by_value:
        local_t2p_l851_e0ba5d4a20_0 = local_t2p_l851_e0ba5d4a20_0._value if not local_t2p_l851_e0ba5d4a20_0._state else local_t2p_l851_e0ba5d4a20_0.get()
        local_t2p_l852_424eb2d74c_1 = local_t2p_l852_424eb2d74c_1._value if not local_t2p_l852_424eb2d74c_1._state else local_t2p_l852_424eb2d74c_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c25ca2772, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c25ca2772:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c25ca2772 = True
    try:
        value_3 = local_t2p_l852_424eb2d74c_1
        value_4 = local_t2p_l851_e0ba5d4a20_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_c0c0d85ccc(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_c0c0d85ccc, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_c0c0d85ccc), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value
