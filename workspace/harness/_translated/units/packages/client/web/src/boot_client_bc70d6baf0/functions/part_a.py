# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_fce7c254f9 = False
def fn_packages_client_web_src_boot_client_ts_t_fce7c254f9(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_fce7c254f9"
    if not _by_value:
        local_t2p_l142_7614050236_3 = local_t2p_l142_7614050236_3._value if not local_t2p_l142_7614050236_3._state else local_t2p_l142_7614050236_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_fce7c254f9, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_fce7c254f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_fce7c254f9 = True
    try:
        value_5 = local_t2p_l142_7614050236_3
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_5, True)
        local_t2p_l143_6d81c35155_6 = value_6
        value_8 = local_t2p_l143_6d81c35155_6
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "name", True)
        local_t2p_l144_afba9a0f90_9 = value_9
        value_11 = local_t2p_l143_6d81c35155_6
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "reason", True)
        local_t2p_l145_0cd52f4c23_12 = value_12
        value_14 = ""
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = local_t2p_l144_afba9a0f90_9
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_16, True)
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_15, value_17, True)
        value_19 = ": "
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = local_t2p_l145_0cd52f4c23_12
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_21, True)
        value_23 = ""
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_22, value_24, True)
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_20, value_25, True)
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_18, value_26, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_5b2d1c49c8 = False
def fn_packages_client_web_src_boot_client_ts_t_5b2d1c49c8(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3, local_t2p_l169_cfb1510321_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_5b2d1c49c8"
    if not _by_value:
        local_t2p_l165_e9f40e69ab_0 = local_t2p_l165_e9f40e69ab_0._value if not local_t2p_l165_e9f40e69ab_0._state else local_t2p_l165_e9f40e69ab_0.get()
        local_t2p_l169_cfb1510321_4 = local_t2p_l169_cfb1510321_4._value if not local_t2p_l169_cfb1510321_4._state else local_t2p_l169_cfb1510321_4.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_5b2d1c49c8, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_5b2d1c49c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_5b2d1c49c8 = True
    try:
        value_6 = local_t2p_l169_cfb1510321_4
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_6, True)
        local_t2p_l170_ee05324780_7 = value_7
        value_9 = local_t2p_l170_ee05324780_7
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "name", True)
        local_t2p_l171_a234491217_10 = value_10
        value_12 = local_t2p_l170_ee05324780_7
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "reason", True)
        local_t2p_l172_329f1406cf_13 = value_13
        value_15 = ""
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = local_t2p_l171_a234491217_10
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_17, True)
        value_19 = ""
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_18, value_20, True)
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_16, value_21, True)
        value_23 = local_t2p_l165_e9f40e69ab_0
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = local_t2p_l171_a234491217_10
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l173_06567c6827_28 = _Cell(value_28)
        value_30 = local_t2p_l173_06567c6827_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_24, value_25, value_31, "isRequired", True, True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_35 = " (required)"
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
            value_34 = value_36
        else:
            value_37 = ""
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
            value_34 = value_38
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_34, True)
        value_40 = ": "
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_39, value_41, True)
        value_43 = local_t2p_l172_329f1406cf_13
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_43, True)
        value_45 = ""
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_44, value_46, True)
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_42, value_47, True)
        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_22, value_48, True)
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_9043818acd = False
def fn_packages_client_web_src_boot_client_ts_t_9043818acd(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2, local_t2p_l218_d0778f7314_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_9043818acd"
    if not _by_value:
        local_t2p_l215_d22d0faa12_0 = local_t2p_l215_d22d0faa12_0._value if not local_t2p_l215_d22d0faa12_0._state else local_t2p_l215_d22d0faa12_0.get()
        local_t2p_l216_8c17a7d239_1 = local_t2p_l216_8c17a7d239_1._value if not local_t2p_l216_8c17a7d239_1._state else local_t2p_l216_8c17a7d239_1.get()
        local_t2p_l218_d0778f7314_3 = local_t2p_l218_d0778f7314_3._value if not local_t2p_l218_d0778f7314_3._state else local_t2p_l218_d0778f7314_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_9043818acd, unit_4bfcc7e927f9, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_9043818acd:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_boot_client_ts_t_9043818acd = True
    try:
        value_5 = local_t2p_l218_d0778f7314_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l215_d22d0faa12_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l216_8c17a7d239_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l218_d0778f7314_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_1f3c6945e6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_aa323c3aec = False
def fn_packages_client_web_src_boot_client_ts_t_aa323c3aec(state, local_t2p_l220_e44eb8cb0e_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_aa323c3aec"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_0 = local_t2p_l220_e44eb8cb0e_0._value if not local_t2p_l220_e44eb8cb0e_0._state else local_t2p_l220_e44eb8cb0e_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_aa323c3aec, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_aa323c3aec:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_aa323c3aec = True
    try:
        value_2 = local_t2p_l220_e44eb8cb0e_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_46a8ca2b69 = False
def fn_packages_client_web_src_boot_client_ts_t_46a8ca2b69(state, local_t2p_l258_e93f55970c_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_46a8ca2b69"
    if not _by_value:
        local_t2p_l258_e93f55970c_0 = local_t2p_l258_e93f55970c_0._value if not local_t2p_l258_e93f55970c_0._state else local_t2p_l258_e93f55970c_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_46a8ca2b69, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_46a8ca2b69:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_46a8ca2b69 = True
    try:
        value_2 = local_t2p_l258_e93f55970c_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "missing_5058", "missing", False, True)
        value_4 = local_t2p_l258_e93f55970c_0
        def value_5():
            def invoke(argument0):
                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_de63edb8fd(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_de63edb8fd, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_de63edb8fd), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_bf36f8d9b5 = False
def fn_packages_client_web_src_boot_client_ts_t_bf36f8d9b5(state, local_t2p_l266_fee92970db_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_bf36f8d9b5"
    if not _by_value:
        local_t2p_l266_fee92970db_0 = local_t2p_l266_fee92970db_0._value if not local_t2p_l266_fee92970db_0._state else local_t2p_l266_fee92970db_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_bf36f8d9b5, unit_71f191ac0b89, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_bf36f8d9b5:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_bf36f8d9b5 = True
    try:
        value_2 = local_t2p_l266_fee92970db_0
        value_3 = local_t2p_l266_fee92970db_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_c1699f28b9(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_c1699f28b9, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_c1699f28b9), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_fbe99bc08e = False
def fn_packages_client_web_src_boot_client_ts_t_fbe99bc08e(state, local_t2p_l272_de3e04135b_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_fbe99bc08e"
    if not _by_value:
        local_t2p_l272_de3e04135b_0 = local_t2p_l272_de3e04135b_0._value if not local_t2p_l272_de3e04135b_0._state else local_t2p_l272_de3e04135b_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_fbe99bc08e, unit_4bfcc7e927f9, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_fbe99bc08e:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_fbe99bc08e = True
    try:
        value_2 = local_t2p_l272_de3e04135b_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, value_2, "@t2:async:5347:5403:arguments", True)
        value_4 = local_t2p_l272_de3e04135b_0
        def value_5():
            def invoke(argument0):
                return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_21a794886f(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_21a794886f, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_21a794886f), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_c045ae36f1 = False
def fn_packages_client_web_src_boot_client_ts_t_c045ae36f1(state, local_t2p_l341_e05c5baa67_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_c045ae36f1"
    if not _by_value:
        local_t2p_l341_e05c5baa67_0 = local_t2p_l341_e05c5baa67_0._value if not local_t2p_l341_e05c5baa67_0._state else local_t2p_l341_e05c5baa67_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_c045ae36f1, unit_4bfcc7e927f9, unit_a28d0c353178, unit_ac2a4879f67a, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_c045ae36f1:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_c045ae36f1 = True
    try:
        value_2 = local_t2p_l341_e05c5baa67_0
        def value_3():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_42fc5fcab2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_3()
            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_42fc5fcab2, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_42fc5fcab2), (state, ))
        value_4 = value_3()
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "warn", 1.0, "", False, True, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_5, True)
        value_7 = local_t2p_l341_e05c5baa67_0
        def value_8():
            def invoke(argument0):
                return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c(state, _Cell(argument0))
            def clone():
                return value_8()
            return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c), (state, ))
        value_9 = value_8()
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_5fbd3386e9 = False
def fn_packages_client_web_src_boot_client_ts_t_5fbd3386e9(state, local_t2p_l343_a5205c3b57_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_5fbd3386e9"
    if not _by_value:
        local_t2p_l343_a5205c3b57_0 = local_t2p_l343_a5205c3b57_0._value if not local_t2p_l343_a5205c3b57_0._state else local_t2p_l343_a5205c3b57_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_5fbd3386e9, unit_5235196eaa86, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_5fbd3386e9:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_5fbd3386e9 = True
    try:
        value_2 = local_t2p_l343_a5205c3b57_0
        value_3 = local_t2p_l343_a5205c3b57_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:4382:4454:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l343_a5205c3b57_0
        def value_7():
            def invoke(argument0):
                return unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_c0d112aefb(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_c0d112aefb, invoke, clone, state._function_code(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_c0d112aefb), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_35b5fb6d70 = False
def fn_packages_client_web_src_boot_client_ts_t_35b5fb6d70(state, local_t2p_l359_4d42653e51_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_35b5fb6d70"
    if not _by_value:
        local_t2p_l359_4d42653e51_0 = local_t2p_l359_4d42653e51_0._value if not local_t2p_l359_4d42653e51_0._state else local_t2p_l359_4d42653e51_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_35b5fb6d70, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d2858cf93062, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_35b5fb6d70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_35b5fb6d70 = True
    try:
        value_2 = local_t2p_l359_4d42653e51_0
        value_3 = local_t2p_l359_4d42653e51_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "fiber_6432", True)
        local_t2p_l360_0fb3d2e78f_4 = value_4
        value_6 = local_t2p_l360_0fb3d2e78f_4
        value_7 = "await"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l361_5f6d7b4964_9 = value_9
        value_11 = local_t2p_l360_0fb3d2e78f_4
        value_12 = local_t2p_l361_5f6d7b4964_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l362_879b73cb89_13 = value_13
        value_15 = local_t2p_l362_879b73cb89_13
        value_16 = local_t2p_l360_0fb3d2e78f_4
        value_17 = local_t2p_l361_5f6d7b4964_9
        value_18 = _Vector([], 0)
        local_t2p_l363_609a962c3d_18 = _Cell(value_18)
        value_20 = local_t2p_l363_609a962c3d_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_23, True)
        value_25 = local_t2p_l359_4d42653e51_0
        def value_26():
            def invoke(argument0):
                return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_afb3874fa9(state, _Cell(argument0))
            def clone():
                return value_26()
            return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_afb3874fa9, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_afb3874fa9), (state, ))
        value_27 = value_26()
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_27, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_62dd76d1a6 = False
def fn_packages_client_web_src_boot_client_ts_t_62dd76d1a6(state, local_t2p_l368_362cc58a57_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_62dd76d1a6"
    if not _by_value:
        local_t2p_l368_362cc58a57_0 = local_t2p_l368_362cc58a57_0._value if not local_t2p_l368_362cc58a57_0._state else local_t2p_l368_362cc58a57_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_62dd76d1a6, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_62dd76d1a6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_62dd76d1a6 = True
    try:
        value_2 = local_t2p_l368_362cc58a57_0
        value_3 = local_t2p_l368_362cc58a57_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:6432:6459:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l368_362cc58a57_0
        def value_7():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_9d8417f592(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_9d8417f592, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_9d8417f592), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value
