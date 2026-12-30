# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_loader_status_ts_128afa4f62 = False
def fn_packages_client_web_src_loader_status_ts_128afa4f62(state) -> None:
    "Generated function: fn_packages_client_web_src_loader_status_ts_128afa4f62"
    global _linked_fn_packages_client_web_src_loader_status_ts_128afa4f62, unit_232313f05355, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_loader_status_ts_128afa4f62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_loader_status_ts_128afa4f62 = True
    try:
        value_1 = state.global_packages_client_web_src_loader_status_ts_8b7c37488d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = 0.0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, "PENDING", value_6, True)
        value_8 = local_t2p_l1_135d58562b_2
        value_9 = 1.0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "LOADING", value_10, True)
        value_12 = local_t2p_l1_135d58562b_2
        value_13 = 2.0
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "ACTIVE", value_14, True)
        value_16 = local_t2p_l1_135d58562b_2
        value_17 = 3.0
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_16, "FAILED", value_18, True)
        value_20 = local_t2p_l1_135d58562b_2
        value_21 = 4.0
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "DISPOSED", value_22, True)
        value_24 = local_t2p_l1_135d58562b_2
        value_25 = 5.0
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "UNLOADING", value_26, True)
        value_28 = local_t2p_l1_135d58562b_2
        value_29 = value_28
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_29, True)
        value_31 = state.global_packages_client_web_src_loader_status_ts_99a20eb127
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2_2f5406a576_32 = value_32
        value_34 = local_t2p_l2_2f5406a576_32
        value_35 = state.global_packages_client_web_src_loader_status_ts_8b7c37488d
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_35, "FIBER_STATE", True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "PENDING", True)
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_37, True)
        value_39 = "pending"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_34, value_38, value_40, True)
        value_42 = local_t2p_l2_2f5406a576_32
        value_43 = state.global_packages_client_web_src_loader_status_ts_8b7c37488d
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_43, "FIBER_STATE", True)
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "LOADING", True)
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_45, True)
        value_47 = "loading"
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
        value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_42, value_46, value_48, True)
        value_50 = local_t2p_l2_2f5406a576_32
        value_51 = state.global_packages_client_web_src_loader_status_ts_8b7c37488d
        value_51 = value_51._value if not value_51._state else value_51.get()
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, "FIBER_STATE", True)
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "ACTIVE", True)
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_53, True)
        value_55 = "active"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_50, value_54, value_56, True)
        value_58 = local_t2p_l2_2f5406a576_32
        value_59 = state.global_packages_client_web_src_loader_status_ts_8b7c37488d
        value_59 = value_59._value if not value_59._state else value_59.get()
        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_59, "FIBER_STATE", True)
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "FAILED", True)
        value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_61, True)
        value_63 = "failed"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_58, value_62, value_64, True)
        value_66 = local_t2p_l2_2f5406a576_32
        value_67 = state.global_packages_client_web_src_loader_status_ts_8b7c37488d
        value_67 = value_67._value if not value_67._state else value_67.get()
        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_67, "FIBER_STATE", True)
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "DISPOSED", True)
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_69, True)
        value_71 = "disposed"
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
        value_73 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_66, value_70, value_72, True)
        value_74 = local_t2p_l2_2f5406a576_32
        value_75 = state.global_packages_client_web_src_loader_status_ts_8b7c37488d
        value_75 = value_75._value if not value_75._state else value_75.get()
        value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_75, "FIBER_STATE", True)
        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "UNLOADING", True)
        value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_77, True)
        value_79 = "unloading"
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_74, value_78, value_80, True)
        value_82 = local_t2p_l2_2f5406a576_32
        value_83 = value_82
        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_83, True)
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_loader_status_ts_350d342a94(state):
    "Generated function: fn_packages_client_web_src_loader_status_ts_350d342a94"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_loader_status_ts_33f586803d = False
def fn_packages_client_web_src_loader_status_ts_33f586803d(state) -> None:
    "Generated function: fn_packages_client_web_src_loader_status_ts_33f586803d"
    global _linked_fn_packages_client_web_src_loader_status_ts_33f586803d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_loader_status_ts_33f586803d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_loader_status_ts_33f586803d = True
    try:
        value_1 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_loader_status_ts_200a0d4ced = False
def fn_packages_client_web_src_loader_status_ts_200a0d4ced(state):
    "Generated function: fn_packages_client_web_src_loader_status_ts_200a0d4ced"
    global _linked_fn_packages_client_web_src_loader_status_ts_200a0d4ced, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_loader_status_ts_200a0d4ced:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_loader_status_ts_200a0d4ced = True
    try:
        value_1 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_loader_status_ts_181db7410d(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_loader_status_ts_181db7410d, invoke, clone, state._function_code(fn_packages_client_web_src_loader_status_ts_181db7410d), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "FIBER_STATE", value_1, "FIBER_STATE_614", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn_packages_client_web_src_loader_status_ts_2de5cafcd8(state)
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_loader_status_ts_2de5cafcd8, invoke, clone, state._function_code(fn_packages_client_web_src_loader_status_ts_2de5cafcd8), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "STATE_LABELS", value_6, "STATE_LABELS_1149", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l4_683efe3e44_11 = _Cell(value_11)
        value_13 = local_t2p_l4_683efe3e44_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_loader_status_ts_ff94ef76ec(state):
    "Generated function: fn_packages_client_web_src_loader_status_ts_ff94ef76ec"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l5_b0cb50bf84_1 = _Cell(value_1)
        value_3 = local_t2p_l5_b0cb50bf84_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_loader_status_ts_8cb0d095df(state):
    "Generated function: fn_packages_client_web_src_loader_status_ts_8cb0d095df"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_loader_status_ts_181db7410d(state):
    "Generated function: fn_packages_client_web_src_loader_status_ts_181db7410d"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_loader_status_ts_8b7c37488d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_loader_status_ts_2de5cafcd8(state):
    "Generated function: fn_packages_client_web_src_loader_status_ts_2de5cafcd8"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_loader_status_ts_99a20eb127
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_loader_status_ts_daf813544c = False
def fn_packages_client_web_src_loader_status_ts_daf813544c(state) -> None:
    "Generated function: fn_packages_client_web_src_loader_status_ts_daf813544c"
    global _linked_fn_packages_client_web_src_loader_status_ts_daf813544c, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_loader_status_ts_daf813544c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_loader_status_ts_daf813544c = True
    try:
        value_1 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_loader_status_ts_350d342a94(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_loader_status_ts_350d342a94, invoke, clone, state._function_code(fn_packages_client_web_src_loader_status_ts_350d342a94), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_packages_client_web_src_loader_status_ts_128afa4f62(state)
            def clone():
                return value_4()
            return _Function(fn_packages_client_web_src_loader_status_ts_128afa4f62, invoke, clone, state._function_code(fn_packages_client_web_src_loader_status_ts_128afa4f62), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_packages_client_web_src_loader_status_ts_200a0d4ced(state)
            def clone():
                return value_8()
            return _Function(fn_packages_client_web_src_loader_status_ts_200a0d4ced, invoke, clone, state._function_code(fn_packages_client_web_src_loader_status_ts_200a0d4ced), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_packages_client_web_src_loader_status_ts_ff94ef76ec(state)
            def clone():
                return value_10()
            return _Function(fn_packages_client_web_src_loader_status_ts_ff94ef76ec, invoke, clone, state._function_code(fn_packages_client_web_src_loader_status_ts_ff94ef76ec), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "packages/client/web/src/loader-status.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_loader_status_ts_6d405880c8 = False
def fn_packages_client_web_src_loader_status_ts_6d405880c8(state):
    "Generated function: fn_packages_client_web_src_loader_status_ts_6d405880c8"
    global _linked_fn_packages_client_web_src_loader_status_ts_6d405880c8, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_loader_status_ts_6d405880c8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_loader_status_ts_6d405880c8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "FIBER_STATE", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_loader_status_ts_f481834ed6 = False
def fn_packages_client_web_src_loader_status_ts_f481834ed6(state):
    "Generated function: fn_packages_client_web_src_loader_status_ts_f481834ed6"
    global _linked_fn_packages_client_web_src_loader_status_ts_f481834ed6, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_loader_status_ts_f481834ed6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_loader_status_ts_f481834ed6 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "STATE_LABELS", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_loader_status_ts_ab3b57e492 = False
def fn_packages_client_web_src_loader_status_ts_ab3b57e492(state):
    "Generated function: fn_packages_client_web_src_loader_status_ts_ab3b57e492"
    global _linked_fn_packages_client_web_src_loader_status_ts_ab3b57e492, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_loader_status_ts_ab3b57e492:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_loader_status_ts_ab3b57e492 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_loader_status_ts_ddbc3db81c(state) -> None:
    "Generated function: fn_packages_client_web_src_loader_status_ts_ddbc3db81c"
    try:
        value_1 = fn_packages_client_web_src_loader_status_ts_daf813544c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
