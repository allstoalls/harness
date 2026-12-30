# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311:
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_0 = local_t2p_l133_93c8fd8dd5_0._value if not local_t2p_l133_93c8fd8dd5_0._state else local_t2p_l133_93c8fd8dd5_0.get()
        local_t2p_l134_a802cd0be7_1 = local_t2p_l134_a802cd0be7_1._value if not local_t2p_l134_a802cd0be7_1._state else local_t2p_l134_a802cd0be7_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332, unit_73fb79184e9a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332 = True
    try:
        value_4 = local_t2p_l133_93c8fd8dd5_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l134_a802cd0be7_1
        value_7 = unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2(state, local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2"
    if not _by_value:
        local_t2p_l269_2fffba3d24_0 = local_t2p_l269_2fffba3d24_0._value if not local_t2p_l269_2fffba3d24_0._state else local_t2p_l269_2fffba3d24_0.get()
        local_t2p_l270_e75ef8568a_1 = local_t2p_l270_e75ef8568a_1._value if not local_t2p_l270_e75ef8568a_1._state else local_t2p_l270_e75ef8568a_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2, unit_4510969f2f81, unit_5050791fda55, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2 = True
    try:
        value_3 = local_t2p_l270_e75ef8568a_1
        value_4 = local_t2p_l270_e75ef8568a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "context", True)
        local_t2p_l271_bf8de92c10_6 = value_6
        value_8 = local_t2p_l271_bf8de92c10_6
        value_9 = "waterfall"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l272_de3e04135b_11 = value_11
        value_13 = local_t2p_l271_bf8de92c10_6
        value_14 = local_t2p_l272_de3e04135b_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l273_599ca134c8_15 = value_15
        value_17 = local_t2p_l273_599ca134c8_15
        value_18 = local_t2p_l271_bf8de92c10_6
        value_19 = local_t2p_l272_de3e04135b_11
        value_20 = "loader/patch-context"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l270_e75ef8568a_1
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_23, True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l270_e75ef8568a_1
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l270_e75ef8568a_1
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_29, "diff_3827", True)
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l269_2fffba3d24_0
        value_33 = _Cell(value_32)
        def value_34(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_35 = capture0._value if not capture0._state else capture0.get()
                value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                value_37 = _Cell(value_36)
                value_38 = capture1._value if not capture1._state else capture1.get()
                value_39 = _Cell(value_38)
                value_40 = capture2._value if not capture2._state else capture2.get()
                value_41 = _Cell(value_40)
                return value_34(value_37, value_39, value_41)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8), (state, capture0, capture1, capture2,))
        value_42 = value_34(value_28, value_31, value_33)
        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 0.0, value_42, True)
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_22, value_25, value_44], 3)
        local_t2p_l274_814c01004e_45 = _Cell(value_45)
        value_47 = local_t2p_l274_814c01004e_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_48, True)
        value_50 = value_49
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_50, True)
        value_52 = local_t2p_l270_e75ef8568a_1
        value_53 = local_t2p_l269_2fffba3d24_0
        value_54 = _Cell(value_53)
        def value_55(capture0):
            def invoke(argument1):
                return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2(state, capture0, _Cell(argument1))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _Cell(value_56)
                return value_55(value_57)
            return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2), (state, capture0,))
        value_58 = value_55(value_54)
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_52, value_58, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8"
    if not _by_value:
        local_t2p_l306_e215249c92_0 = local_t2p_l306_e215249c92_0._value if not local_t2p_l306_e215249c92_0._state else local_t2p_l306_e215249c92_0.get()
        local_t2p_l307_165bfd6498_1 = local_t2p_l307_165bfd6498_1._value if not local_t2p_l307_165bfd6498_1._state else local_t2p_l307_165bfd6498_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8, unit_40369aa6799f, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8 = True
    try:
        value_3 = local_t2p_l307_165bfd6498_1
        value_4 = local_t2p_l307_165bfd6498_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "fiber", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l307_165bfd6498_1
        value_9 = local_t2p_l306_e215249c92_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632(state, local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632"
    if not _by_value:
        local_t2p_l434_82ee72bd7a_0 = local_t2p_l434_82ee72bd7a_0._value if not local_t2p_l434_82ee72bd7a_0._state else local_t2p_l434_82ee72bd7a_0.get()
        local_t2p_l435_db9aa165d2_1 = local_t2p_l435_db9aa165d2_1._value if not local_t2p_l435_db9aa165d2_1._state else local_t2p_l435_db9aa165d2_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632, unit_40369aa6799f, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632 = True
    try:
        def value_3():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_3()
            return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe), (state, ))
        value_4 = value_3()
        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_entry_ts:1261", "sortKeys", 1.0, "", True, True, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l435_db9aa165d2_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "options", True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l436_f9299e6a57_11 = _Cell(value_11)
        value_13 = local_t2p_l436_f9299e6a57_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_14, "sortKeys", True, True)
        value_16 = local_t2p_l435_db9aa165d2_1
        value_17 = local_t2p_l434_82ee72bd7a_0
        value_18 = _Cell(value_17)
        def value_19(capture0):
            def invoke(argument1):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a(state, capture0, _Cell(argument1))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                return value_19(value_21)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a), (state, capture0,))
        value_22 = value_19(value_18)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4(state, local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4"
    if not _by_value:
        local_t2p_l437_889804e607_0 = local_t2p_l437_889804e607_0._value if not local_t2p_l437_889804e607_0._state else local_t2p_l437_889804e607_0.get()
        local_t2p_l438_aa2616c465_1 = local_t2p_l438_aa2616c465_1._value if not local_t2p_l438_aa2616c465_1._state else local_t2p_l438_aa2616c465_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4 = True
    try:
        value_3 = local_t2p_l438_aa2616c465_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l439_3c123da189_4 = value_4
        value_6 = "options"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l440_8d797c0d3a_7 = value_7
        value_9 = local_t2p_l438_aa2616c465_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "options_4565", True)
        local_t2p_l441_8510a59661_10 = value_10
        value_12 = local_t2p_l439_3c123da189_4
        value_13 = local_t2p_l440_8d797c0d3a_7
        value_14 = local_t2p_l441_8510a59661_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l441_8510a59661_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l438_aa2616c465_1
        value_20 = local_t2p_l437_889804e607_0
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632(state, capture0, _Cell(argument1))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                return value_22(value_24)
            return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632), (state, capture0,))
        value_25 = value_22(value_21)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308(state, local_t2p_l456_b9221b7e47_0, local_t2p_l457_5c93c63624_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308"
    if not _by_value:
        local_t2p_l456_b9221b7e47_0 = local_t2p_l456_b9221b7e47_0._value if not local_t2p_l456_b9221b7e47_0._state else local_t2p_l456_b9221b7e47_0.get()
        local_t2p_l457_5c93c63624_1 = local_t2p_l457_5c93c63624_1._value if not local_t2p_l457_5c93c63624_1._state else local_t2p_l457_5c93c63624_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308 = True
    try:
        value_3 = local_t2p_l457_5c93c63624_1
        value_4 = local_t2p_l457_5c93c63624_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "legacy_4640", value_5, True)
        value_7 = local_t2p_l457_5c93c63624_1
        value_8 = local_t2p_l456_b9221b7e47_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d(state, local_t2p_l465_674f3ec0aa_0, local_t2p_l466_b2a921a891_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d"
    if not _by_value:
        local_t2p_l465_674f3ec0aa_0 = local_t2p_l465_674f3ec0aa_0._value if not local_t2p_l465_674f3ec0aa_0._state else local_t2p_l465_674f3ec0aa_0.get()
        local_t2p_l466_b2a921a891_1 = local_t2p_l466_b2a921a891_1._value if not local_t2p_l466_b2a921a891_1._state else local_t2p_l466_b2a921a891_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d, unit_2ba5cc3acfc5, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d = True
    try:
        value_3 = local_t2p_l466_b2a921a891_1
        value_4 = False
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_4,))
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l466_b2a921a891_1
        value_8 = local_t2p_l465_674f3ec0aa_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a(state, local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a"
    if not _by_value:
        local_t2p_l473_c953517ffb_0 = local_t2p_l473_c953517ffb_0._value if not local_t2p_l473_c953517ffb_0._state else local_t2p_l473_c953517ffb_0.get()
        local_t2p_l474_1c07885d0b_1 = local_t2p_l474_1c07885d0b_1._value if not local_t2p_l474_1c07885d0b_1._state else local_t2p_l474_1c07885d0b_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a = True
    try:
        value_3 = local_t2p_l474_1c07885d0b_1
        value_4 = False
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_4,))
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l474_1c07885d0b_1
        value_8 = local_t2p_l473_c953517ffb_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5(state, local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5"
    if not _by_value:
        local_t2p_l475_7e914a0058_0 = local_t2p_l475_7e914a0058_0._value if not local_t2p_l475_7e914a0058_0._state else local_t2p_l475_7e914a0058_0.get()
        local_t2p_l476_ffeb3cef7b_1 = local_t2p_l476_ffeb3cef7b_1._value if not local_t2p_l476_ffeb3cef7b_1._state else local_t2p_l476_ffeb3cef7b_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5 = True
    try:
        value_3 = local_t2p_l476_ffeb3cef7b_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = _storage._equal_e18b50ad06c684(value_4, value_5)
        if value_6:
            value_7 = local_t2p_l476_ffeb3cef7b_1
            value_8 = local_t2p_l475_7e914a0058_0
            value_9 = _Cell(value_8)
            def value_10(capture0):
                def invoke(argument1):
                    return fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a(state, capture0, _Cell(argument1))
                def clone():
                    value_11 = capture0._value if not capture0._state else capture0.get()
                    value_12 = _Cell(value_11)
                    return value_10(value_12)
                return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a), (state, capture0,))
            value_13 = value_10(value_9)
            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        else:
            value_15 = local_t2p_l476_ffeb3cef7b_1
            value_16 = local_t2p_l475_7e914a0058_0
            value_17 = _Cell(value_16)
            def value_18(capture0):
                def invoke(argument1):
                    return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd(state, capture0, _Cell(argument1))
                def clone():
                    value_19 = capture0._value if not capture0._state else capture0.get()
                    value_20 = _Cell(value_19)
                    return value_18(value_20)
                return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd), (state, capture0,))
            value_21 = value_18(value_17)
            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1(state, local_t2p_l680_60d4bff0cf_0, local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1"
    if not _by_value:
        local_t2p_l681_68a5fc9c41_1 = local_t2p_l681_68a5fc9c41_1._value if not local_t2p_l681_68a5fc9c41_1._state else local_t2p_l681_68a5fc9c41_1.get()
        local_t2p_l682_ba80ab6d2f_2 = local_t2p_l682_ba80ab6d2f_2._value if not local_t2p_l682_ba80ab6d2f_2._state else local_t2p_l682_ba80ab6d2f_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1, unit_02e8c38ac988, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f0ba9b9a908a, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1 = True
    try:
        value_4 = local_t2p_l682_ba80ab6d2f_2
        value_5 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, "ModuleNotFoundError", "ModuleNotFoundError", True)
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "location", False, True)
            local_t2p_l683_80b808841d_11 = value_11
            value_13 = local_t2p_l683_80b808841d_11
            value_14 = local_t2p_l681_68a5fc9c41_1
            local_t2p_l684_6b13b4dad6_14 = value_14
            value_16 = local_t2p_l684_6b13b4dad6_14
            value_17 = "getLocation"
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
            local_t2p_l685_bed57af6b0_19 = value_19
            value_21 = local_t2p_l684_6b13b4dad6_14
            value_22 = local_t2p_l685_bed57af6b0_19
            value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
            local_t2p_l686_92366ffb5a_23 = value_23
            value_25 = local_t2p_l686_92366ffb5a_23
            value_26 = local_t2p_l684_6b13b4dad6_14
            value_27 = local_t2p_l685_bed57af6b0_19
            def value_28():
                nonlocal local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2
                value_29 = "name"
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                value_31 = _Cell(value_30)
                value_32 = _Vector([value_31], 1)
                local_t2p_l687_bc56bf406b_32 = _Cell(value_32)
                value_34 = local_t2p_l687_bc56bf406b_32
                value_35 = value_34
                return value_35
            value_36 = value_28()
            value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_36, True)
            value_38 = _Cell(value_37)
            value_39 = _Vector([value_38], 1)
            local_t2p_l688_493fa9e565_39 = _Cell(value_39)
            value_41 = local_t2p_l688_493fa9e565_39
            value_42 = value_41
            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_42, True)
            value_44 = value_43
            value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_44, True)
            value_46 = local_t2p_l683_80b808841d_11
            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
            if value_48:
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "first", False, True)
                local_t2p_l689_b1b645e8d3_49 = value_49
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hints", False, True)
                local_t2p_l690_e5fb00f723_51 = value_51
                def value_53():
                    nonlocal local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2
                    value_54 = local_t2p_l682_ba80ab6d2f_2
                    value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "message", True)
                    local_t2p_l691_23161ab220_55 = value_55
                    value_57 = local_t2p_l691_23161ab220_55
                    value_58 = "split"
                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                    value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
                    local_t2p_l692_134db50d7d_60 = value_60
                    value_62 = local_t2p_l691_23161ab220_55
                    value_63 = local_t2p_l692_134db50d7d_60
                    value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
                    local_t2p_l693_291882e2f9_64 = value_64
                    value_66 = local_t2p_l693_291882e2f9_64
                    value_67 = local_t2p_l691_23161ab220_55
                    value_68 = local_t2p_l692_134db50d7d_60
                    value_69 = "\n"
                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                    value_71 = _Cell(value_70)
                    value_72 = _Vector([value_71], 1)
                    local_t2p_l694_4663863b8a_72 = _Cell(value_72)
                    value_74 = local_t2p_l694_4663863b8a_72
                    value_75 = value_74
                    value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_75, True)
                    value_77 = value_76
                    return value_77
                value_78 = value_53()
                value_79 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_78, True)
                local_t2p_l695_c036deef79_79 = value_79
                value_81 = local_t2p_l689_b1b645e8d3_49
                def value_82():
                    nonlocal local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2
                    local_t2p_l696_cdc11a75b6_82 = _Cell(None, False)
                    value_84 = None
                    try:
                        try:
                            value_86 = local_t2p_l695_c036deef79_79
                            value_87 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_86, 0.0, True)
                            local_t2p_l696_cdc11a75b6_82._value = value_87
                            local_t2p_l696_cdc11a75b6_82._state = 0
                        except _Thrown as value_85:
                            if value_85.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l697_7c5a81d2ed_87 = _Cell(value_85.value)
                                value_89 = None
                                try:
                                    try:
                                        value_91 = None
                                        try:
                                            try:
                                                def value_93():
                                                    nonlocal local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2
                                                    value_94 = local_t2p_l695_c036deef79_79
                                                    value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_94, True)
                                                value_93()
                                            except _Thrown as value_92:
                                                if value_92.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l698_842daee19c_95 = _Cell(value_92.value)
                                                else:
                                                    raise
                                        except BaseException as value_92:
                                            value_91 = value_92
                                        if not isinstance(value_91, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_91):
                                                    pass
                                            except BaseException as value_92:
                                                value_91 = value_92
                                        if value_91 is not None:
                                            raise value_91
                                    except _Thrown as value_90:
                                        if value_90.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l699_7be156771c_96 = _Cell(value_90.value)
                                        else:
                                            raise
                                except BaseException as value_90:
                                    value_89 = value_90
                                if not isinstance(value_89, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_89):
                                            pass
                                    except BaseException as value_90:
                                        value_89 = value_90
                                if value_89 is not None:
                                    raise value_89
                                value_98 = local_t2p_l697_7c5a81d2ed_87._value if not local_t2p_l697_7c5a81d2ed_87._state else local_t2p_l697_7c5a81d2ed_87.get()
                                raise _Thrown("_exception_e18b50ad06c684", value_98, True)
                            else:
                                raise
                    except BaseException as value_85:
                        value_84 = value_85
                    if not isinstance(value_84, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_84):
                                pass
                        except BaseException as value_85:
                            value_84 = value_85
                    if value_84 is not None:
                        raise value_84
                    value_99 = local_t2p_l696_cdc11a75b6_82._value if not local_t2p_l696_cdc11a75b6_82._state else local_t2p_l696_cdc11a75b6_82.get()
                    value_100 = value_99
                    return value_100
                value_101 = value_82()
                value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_101, True)
                value_103 = local_t2p_l690_e5fb00f723_51
                def value_104():
                    nonlocal local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2
                    local_t2p_l700_7aaa304b72_104 = _Cell(None, False)
                    value_106 = None
                    try:
                        try:
                            value_108 = local_t2p_l695_c036deef79_79
                            value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141(state, value_108, 1.0, True)
                            local_t2p_l700_7aaa304b72_104._value = value_109
                            local_t2p_l700_7aaa304b72_104._state = 0
                        except _Thrown as value_107:
                            if value_107.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l701_5f794eb7c4_109 = _Cell(value_107.value)
                                value_111 = None
                                try:
                                    try:
                                        value_113 = None
                                        try:
                                            try:
                                                def value_115():
                                                    nonlocal local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2
                                                    value_116 = local_t2p_l695_c036deef79_79
                                                    value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_116, True)
                                                value_115()
                                            except _Thrown as value_114:
                                                if value_114.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l702_aeca9e656a_117 = _Cell(value_114.value)
                                                else:
                                                    raise
                                        except BaseException as value_114:
                                            value_113 = value_114
                                        if not isinstance(value_113, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_113):
                                                    pass
                                            except BaseException as value_114:
                                                value_113 = value_114
                                        if value_113 is not None:
                                            raise value_113
                                    except _Thrown as value_112:
                                        if value_112.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l703_80f3c30de0_118 = _Cell(value_112.value)
                                        else:
                                            raise
                                except BaseException as value_112:
                                    value_111 = value_112
                                if not isinstance(value_111, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_111):
                                            pass
                                    except BaseException as value_112:
                                        value_111 = value_112
                                if value_111 is not None:
                                    raise value_111
                                value_120 = local_t2p_l701_5f794eb7c4_109._value if not local_t2p_l701_5f794eb7c4_109._state else local_t2p_l701_5f794eb7c4_109.get()
                                raise _Thrown("_exception_e18b50ad06c684", value_120, True)
                            else:
                                raise
                    except BaseException as value_107:
                        value_106 = value_107
                    if not isinstance(value_106, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_106):
                                pass
                        except BaseException as value_107:
                            value_106 = value_107
                    if value_106 is not None:
                        raise value_106
                    value_121 = local_t2p_l700_7aaa304b72_104._value if not local_t2p_l700_7aaa304b72_104._state else local_t2p_l700_7aaa304b72_104.get()
                    value_122 = value_121
                    return value_122
                value_123 = value_104()
                value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_103, value_123, True)
                value_125 = local_t2p_l695_c036deef79_79
                value_126 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_125, 2.0, True)
                value_127 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
                value_127 = value_127._value if not value_127._state else value_127.get()
                value_128 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_127, "relocate", "relocate", True)
                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_130():
                    nonlocal local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2
                    value_131 = local_t2p_l682_ba80ab6d2f_2
                    value_132 = _Cell(value_131)
                    value_133 = _Vector([], 0)
                    local_t2p_l704_98633b8250_133 = _Cell(value_133)
                    value_135 = local_t2p_l704_98633b8250_133._value if not local_t2p_l704_98633b8250_133._state else local_t2p_l704_98633b8250_133.get()
                    value_136 = ""
                    value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                    value_138 = local_t2p_l689_b1b645e8d3_49
                    value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
                    value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_139, True)
                    value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_137, value_140, True)
                    value_142 = " (at name, "
                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                    value_144 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
                    value_144 = value_144._value if not value_144._state else value_144.get()
                    value_145 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_144, "formatLocation", "formatLocation", True)
                    value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_147 = local_t2p_l683_80b808841d_11
                    value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147, True)
                    value_149 = _Cell(value_148)
                    value_150 = _Vector([value_149], 1)
                    local_t2p_l705_e7f5534963_150 = _Cell(value_150)
                    value_152 = local_t2p_l705_e7f5534963_150
                    value_153 = value_152
                    value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_145, value_146, value_153, "formatLocation", True, True)
                    value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_154, True)
                    value_156 = ")"
                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                    value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_155, value_157, True)
                    value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_143, value_158, True)
                    value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_141, value_159, True)
                    value_161 = value_135.capacity
                    try:
                        value_135.cells.append(_Cell(value_160))
                        value_162 = len(value_135.cells)
                        value_135.capacity = value_161 if value_162 <= value_161 else max(value_162, max(1, value_161 * 2))
                        if value_135.capacity != value_161:
                            value_135.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_163 = local_t2p_l704_98633b8250_133
                    value_164 = local_t2p_l690_e5fb00f723_51
                    value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
                    value_166 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_163, value_165, True)
                    value_167 = local_t2p_l704_98633b8250_133
                    value_168 = value_167
                    value_169 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_168, True)
                    local_t2p_l706_09657225a7_169 = value_169
                    value_171 = local_t2p_l706_09657225a7_169
                    value_172 = "join"
                    value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                    value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_171, value_173, True)
                    local_t2p_l707_808941561b_174 = value_174
                    value_176 = local_t2p_l706_09657225a7_169
                    value_177 = local_t2p_l707_808941561b_174
                    value_178 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_176, value_177, True)
                    local_t2p_l708_5e30f2c0b4_178 = value_178
                    value_180 = local_t2p_l708_5e30f2c0b4_178
                    value_181 = local_t2p_l706_09657225a7_169
                    value_182 = local_t2p_l707_808941561b_174
                    value_183 = "\n"
                    value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                    value_185 = _Cell(value_184)
                    value_186 = _Vector([value_185], 1)
                    local_t2p_l709_b1faa52625_186 = _Cell(value_186)
                    value_188 = local_t2p_l709_b1faa52625_186
                    value_189 = value_188
                    value_190 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_180, value_181, value_182, value_189, True)
                    value_191 = value_190
                    value_192 = _Cell(value_191)
                    value_193 = local_t2p_l681_68a5fc9c41_1
                    local_t2p_l710_4392852b6a_193 = value_193
                    value_195 = local_t2p_l710_4392852b6a_193
                    value_196 = "getOuterStack"
                    value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                    value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_195, value_197, True)
                    local_t2p_l711_e6ca9a797e_198 = value_198
                    value_200 = local_t2p_l710_4392852b6a_193
                    value_201 = local_t2p_l711_e6ca9a797e_198
                    value_202 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_200, value_201, True)
                    local_t2p_l712_bf83713cf2_202 = value_202
                    value_204 = local_t2p_l712_bf83713cf2_202
                    value_205 = local_t2p_l710_4392852b6a_193
                    value_206 = local_t2p_l711_e6ca9a797e_198
                    value_207 = _Vector([], 0)
                    local_t2p_l713_5ca124dbfe_207 = _Cell(value_207)
                    value_209 = local_t2p_l713_5ca124dbfe_207
                    value_210 = value_209
                    value_211 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_204, value_205, value_206, value_210, True)
                    value_212 = value_211
                    value_213 = _Cell(value_212)
                    value_214 = _Vector([value_132, value_192, value_213], 3)
                    local_t2p_l714_8cfc59fefb_214 = _Cell(value_214)
                    value_216 = local_t2p_l714_8cfc59fefb_214
                    value_217 = value_216
                    return value_217
                value_218 = value_130()
                value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_128, value_129, value_218, "relocate", True, True)
            else:
                pass
        else:
            pass
        value_220 = local_t2p_l681_68a5fc9c41_1
        value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_220, "ctx", True)
        value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_221, "logger", True)
        local_t2p_l715_cfe8407563_222 = value_222
        value_224 = local_t2p_l715_cfe8407563_222
        value_225 = "error"
        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
        value_227 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_224, value_226, True)
        local_t2p_l716_627dc18c6e_227 = value_227
        value_229 = local_t2p_l715_cfe8407563_222
        value_230 = local_t2p_l716_627dc18c6e_227
        value_231 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_229, value_230, True)
        local_t2p_l717_52e2ccf3b4_231 = value_231
        value_233 = local_t2p_l717_52e2ccf3b4_231
        value_234 = local_t2p_l715_cfe8407563_222
        value_235 = local_t2p_l716_627dc18c6e_227
        value_236 = local_t2p_l682_ba80ab6d2f_2
        value_237 = _Cell(value_236)
        value_238 = _Vector([value_237], 1)
        local_t2p_l718_7619bdef54_238 = _Cell(value_238)
        value_240 = local_t2p_l718_7619bdef54_238
        value_241 = value_240
        value_242 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_233, value_234, value_235, value_241, True)
        value_243 = value_242
        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_244)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc(state, local_t2p_l747_6887dac200_0, local_t2p_l748_c69dc87999_1, local_t2p_l749_43b5bcfde9_2, local_t2p_l750_a99328a5cb_3, local_t2p_l751_0ff01b33b6_4, local_t2p_l752_f592c34038_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc"
    if not _by_value:
        local_t2p_l747_6887dac200_0 = local_t2p_l747_6887dac200_0._value if not local_t2p_l747_6887dac200_0._state else local_t2p_l747_6887dac200_0.get()
        local_t2p_l748_c69dc87999_1 = local_t2p_l748_c69dc87999_1._value if not local_t2p_l748_c69dc87999_1._state else local_t2p_l748_c69dc87999_1.get()
        local_t2p_l749_43b5bcfde9_2 = local_t2p_l749_43b5bcfde9_2._value if not local_t2p_l749_43b5bcfde9_2._state else local_t2p_l749_43b5bcfde9_2.get()
        local_t2p_l750_a99328a5cb_3 = local_t2p_l750_a99328a5cb_3._value if not local_t2p_l750_a99328a5cb_3._state else local_t2p_l750_a99328a5cb_3.get()
        local_t2p_l752_f592c34038_5 = local_t2p_l752_f592c34038_5._value if not local_t2p_l752_f592c34038_5._state else local_t2p_l752_f592c34038_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc = True
    try:
        value_7 = local_t2p_l747_6887dac200_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l748_c69dc87999_1
        value_10 = local_t2p_l752_f592c34038_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l749_43b5bcfde9_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l750_a99328a5cb_3
        value_15 = _Cell(value_14)
        value_16 = unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_fn_1e0cbeb649(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322(state, local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322"
    if not _by_value:
        local_t2p_l772_01e028b4d2_0 = local_t2p_l772_01e028b4d2_0._value if not local_t2p_l772_01e028b4d2_0._state else local_t2p_l772_01e028b4d2_0.get()
        local_t2p_l773_25a2d54c13_1 = local_t2p_l773_25a2d54c13_1._value if not local_t2p_l773_25a2d54c13_1._state else local_t2p_l773_25a2d54c13_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322 = True
    try:
        value_3 = local_t2p_l773_25a2d54c13_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l774_f1bfee5ad1_4 = value_4
        value_6 = "_initTask"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l775_706758f197_7 = value_7
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l776_8a3d472d54_9 = value_9
        value_11 = local_t2p_l774_f1bfee5ad1_4
        value_12 = local_t2p_l775_706758f197_7
        value_13 = local_t2p_l776_8a3d472d54_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l776_8a3d472d54_9
        value_16 = value_15
        value_17 = value_16
        value_18 = local_t2p_l773_25a2d54c13_1
        value_19 = local_t2p_l772_01e028b4d2_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1):
                return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11(state, capture0, _Cell(argument1))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_24, True)
        return None
    except _Return as returned:
        return returned.value
