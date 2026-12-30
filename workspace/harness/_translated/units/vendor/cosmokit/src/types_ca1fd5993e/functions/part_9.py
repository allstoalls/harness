# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd = False
def fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd, unit_5d9771473774
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd:
        from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7"
    if not _by_value:
        local_t2p_l143_6d81c35155_0 = local_t2p_l143_6d81c35155_0._value if not local_t2p_l143_6d81c35155_0._state else local_t2p_l143_6d81c35155_0.get()
        local_t2p_l144_afba9a0f90_1 = local_t2p_l144_afba9a0f90_1._value if not local_t2p_l144_afba9a0f90_1._state else local_t2p_l144_afba9a0f90_1.get()
        local_t2p_l146_e0c98ecf34_3 = local_t2p_l146_e0c98ecf34_3._value if not local_t2p_l146_e0c98ecf34_3._state else local_t2p_l146_e0c98ecf34_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, unit_51fda80c043a, unit_cf49a410868e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_e as unit_cf49a410868e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7 = True
    try:
        value_5 = local_t2p_l144_afba9a0f90_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l146_e0c98ecf34_3
        value_8 = local_t2p_l143_6d81c35155_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l146_e0c98ecf34_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = local_t2p_l146_e0c98ecf34_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 1.0, True)
        value_14 = unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_is_312____b2b342fed4(state, value_6, value_7, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db(state, local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, local_t2p_l220_e44eb8cb0e_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_3 = local_t2p_l220_e44eb8cb0e_3._value if not local_t2p_l220_e44eb8cb0e_3._state else local_t2p_l220_e44eb8cb0e_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db = True
    try:
        value_5 = local_t2p_l220_e44eb8cb0e_3
        local_t2p_l221_d6c300ab65_5 = value_5
        value_7 = local_t2p_l221_d6c300ab65_5
        value_8 = "charCodeAt"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l222_6f0d581dde_10 = value_10
        value_12 = local_t2p_l221_d6c300ab65_5
        value_13 = local_t2p_l222_6f0d581dde_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l223_5ab93ccfa9_14 = value_14
        value_16 = local_t2p_l223_5ab93ccfa9_14
        value_17 = local_t2p_l221_d6c300ab65_5
        value_18 = local_t2p_l222_6f0d581dde_10
        value_19 = 0.0
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l224_cf6aece5de_22 = _Cell(value_22)
        value_24 = local_t2p_l224_cf6aece5de_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c(state, local_t2p_l441_8510a59661_0, local_t2p_l442_981916214f_1, local_t2p_l443_7cdff1acde_2, local_t2p_l444_0c7325cf67_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c"
    if not _by_value:
        local_t2p_l444_0c7325cf67_3 = local_t2p_l444_0c7325cf67_3._value if not local_t2p_l444_0c7325cf67_3._state else local_t2p_l444_0c7325cf67_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l445_8af2c7bced_5 = value_5
        value_7 = local_t2p_l445_8af2c7bced_5
        value_8 = "getPrototypeOf"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l446_a340583acc_10 = value_10
        value_12 = local_t2p_l445_8af2c7bced_5
        value_13 = local_t2p_l446_a340583acc_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l447_55e12650b7_14 = value_14
        value_16 = local_t2p_l447_55e12650b7_14
        value_17 = local_t2p_l445_8af2c7bced_5
        value_18 = local_t2p_l446_a340583acc_10
        value_19 = local_t2p_l444_0c7325cf67_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l448_5962b1b3fa_21 = _Cell(value_21)
        value_23 = local_t2p_l448_5962b1b3fa_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "prototype", True)
        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_26, value_28, True)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        local_t2p_l449_a4336b834a_31 = value_31
        value_33 = local_t2p_l449_a4336b834a_31
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_36 = local_t2p_l449_a4336b834a_31
            value_35 = value_36
        else:
            value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l450_ac16e4845a_37 = value_37
            value_39 = local_t2p_l450_ac16e4845a_37
            value_40 = "getPrototypeOf"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
            local_t2p_l451_be64301109_42 = value_42
            value_44 = local_t2p_l450_ac16e4845a_37
            value_45 = local_t2p_l451_be64301109_42
            value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
            local_t2p_l452_bb5b1c697e_46 = value_46
            value_48 = local_t2p_l452_bb5b1c697e_46
            value_49 = local_t2p_l450_ac16e4845a_37
            value_50 = local_t2p_l451_be64301109_42
            value_51 = local_t2p_l444_0c7325cf67_3
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_52], 1)
            local_t2p_l453_89415d9cf4_53 = _Cell(value_53)
            value_55 = local_t2p_l453_89415d9cf4_53
            value_56 = value_55
            value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_56, True)
            value_58 = value_57
            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_58, value_59, True)
            value_61 = value_60
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
            value_35 = value_62
        value_63 = value_35
        return value_63
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1 = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:312", "is", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140 = False
def fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140"
    global _linked_fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hexToArrayBuffer", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637 = False
def fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637"
    global _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "arrayBufferToHex", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
