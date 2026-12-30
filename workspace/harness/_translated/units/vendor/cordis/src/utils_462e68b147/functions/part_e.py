# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa = False
def fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3, local_t2p_l146_e0c98ecf34_4, local_t2p_l147_f90dc91665_5, local_t2p_l148_6d4368a803_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_3 = local_t2p_l145_0cd52f4c23_3._value if not local_t2p_l145_0cd52f4c23_3._state else local_t2p_l145_0cd52f4c23_3.get()
        local_t2p_l146_e0c98ecf34_4 = local_t2p_l146_e0c98ecf34_4._value if not local_t2p_l146_e0c98ecf34_4._state else local_t2p_l146_e0c98ecf34_4.get()
        local_t2p_l147_f90dc91665_5 = local_t2p_l147_f90dc91665_5._value if not local_t2p_l147_f90dc91665_5._state else local_t2p_l147_f90dc91665_5.get()
        local_t2p_l148_6d4368a803_6 = local_t2p_l148_6d4368a803_6._value if not local_t2p_l148_6d4368a803_6._state else local_t2p_l148_6d4368a803_6.get()
    global _linked_fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa = True
    try:
        value_8 = local_t2p_l146_e0c98ecf34_4
        value_9 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, "symbols", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "invoke", True)
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_11, True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        value_14 = not (value_13)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l149_a3697c3e83_18 = value_18
            value_20 = local_t2p_l149_a3697c3e83_18
            value_21 = "apply"
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_20, value_22, True)
            local_t2p_l150_e87f8ce08f_23 = value_23
            value_25 = local_t2p_l149_a3697c3e83_18
            value_26 = local_t2p_l150_e87f8ce08f_23
            value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_26, True)
            local_t2p_l151_9fc4f6207a_27 = value_27
            value_29 = local_t2p_l151_9fc4f6207a_27
            value_30 = local_t2p_l149_a3697c3e83_18
            value_31 = local_t2p_l150_e87f8ce08f_23
            value_32 = local_t2p_l146_e0c98ecf34_4
            value_33 = _Cell(value_32)
            value_34 = local_t2p_l147_f90dc91665_5
            value_35 = _Cell(value_34)
            value_36 = local_t2p_l148_6d4368a803_6
            value_37 = _Cell(value_36)
            value_38 = _Vector([value_33, value_35, value_37], 3)
            local_t2p_l152_3241db987f_38 = _Cell(value_38)
            value_40 = local_t2p_l152_3241db987f_38
            value_41 = value_40
            value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_30, value_31, value_41, True)
            value_43 = value_42
            return value_43
        else:
            pass
        value_44 = local_t2p_l146_e0c98ecf34_4
        value_45 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, "symbols", True)
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "invoke", True)
        value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_44, value_47, True)
        local_t2p_l153_32630c5be0_48 = value_48
        value_50 = local_t2p_l153_32630c5be0_48
        value_51 = "apply"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l154_d6377fcd0c_53 = value_53
        value_55 = local_t2p_l153_32630c5be0_48
        value_56 = local_t2p_l154_d6377fcd0c_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l155_a896252f35_57 = value_57
        value_59 = local_t2p_l155_a896252f35_57
        value_60 = local_t2p_l153_32630c5be0_48
        value_61 = local_t2p_l154_d6377fcd0c_53
        value_62 = local_t2p_l145_0cd52f4c23_3
        value_63 = _Cell(value_62)
        value_64 = local_t2p_l148_6d4368a803_6
        value_65 = _Cell(value_64)
        value_66 = _Vector([value_63, value_65], 2)
        local_t2p_l156_cfe87aebb9_66 = _Cell(value_66)
        value_68 = local_t2p_l156_cfe87aebb9_66
        value_69 = value_68
        value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_69, True)
        value_71 = value_70
        return value_71
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_72
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd = False
def fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd, unit_0173f15dd311, unit_2f7f16dcf2c4, unit_5b13a77dc822, unit_5b26a7a07153, unit_5f1acd6a945c, unit_80b983c76c91, unit_8280125bd534, unit_d0abf5c1cfe2, unit_e747652a7159, unit_f286ad9b615e
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_0 as unit_8280125bd534
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_9 as unit_d0abf5c1cfe2
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_8 as unit_f286ad9b615e
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd = True
    try:
        value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1(state)
            def clone():
                return value_2()
            return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "DisposableList", value_1, "DisposableList_233", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_export_ve_4259f086ff(state)
            def clone():
                return value_7()
            return _Function(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_export_ve_4259f086ff, invoke, clone, state._function_code(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_export_ve_4259f086ff), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "symbols", value_6, "symbols_1175", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b(state)
            def clone():
                return value_12()
            return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isConstructor", value_11, "isConstructor_2661", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442, invoke, clone, state._function_code(fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "joinPrototype", value_16, "joinPrototype_3281", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7(state)
            def clone():
                return value_22()
            return _Function(unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7, invoke, clone, state._function_code(unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isObject", value_21, "isObject_3682", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_26 = value_26._value if not value_26._state else value_26.get()
        def value_27():
            def invoke():
                return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0(state)
            def clone():
                return value_27()
            return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0), (state, ))
        value_28 = value_27()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "getPropertyDescriptor", value_26, "getPropertyDescriptor_3888", value_28, True)
        value_30 = _Cell(value_29)
        value_31 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_31 = value_31._value if not value_31._state else value_31.get()
        def value_32():
            def invoke():
                return unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5(state)
            def clone():
                return value_32()
            return _Function(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5, invoke, clone, state._function_code(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5), (state, ))
        value_33 = value_32()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "getTraceable", value_31, "getTraceable_4220", value_33, True)
        value_35 = _Cell(value_34)
        value_36 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_36 = value_36._value if not value_36._state else value_36.get()
        def value_37():
            def invoke():
                return unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb(state)
            def clone():
                return value_37()
            return _Function(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb, invoke, clone, state._function_code(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "withProps", value_36, "withProps_4610", value_38, True)
        value_40 = _Cell(value_39)
        value_41 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_41 = value_41._value if not value_41._state else value_41.get()
        def value_42():
            def invoke():
                return unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a(state)
            def clone():
                return value_42()
            return _Function(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a, invoke, clone, state._function_code(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a), (state, ))
        value_43 = value_42()
        value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "createCallable", value_41, "createCallable_9297", value_43, True)
        value_45 = _Cell(value_44)
        value_46 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_46 = value_46._value if not value_46._state else value_46.get()
        def value_47():
            def invoke():
                return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2(state)
            def clone():
                return value_47()
            return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2), (state, ))
        value_48 = value_47()
        value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "composeError", value_46, "composeError_10539", value_48, True)
        value_50 = _Cell(value_49)
        value_51 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_51 = value_51._value if not value_51._state else value_51.get()
        def value_52():
            def invoke():
                return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44(state)
            def clone():
                return value_52()
            return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44), (state, ))
        value_53 = value_52()
        value_54 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "buildOuterStack", value_51, "buildOuterStack_11094", value_53, True)
        value_55 = _Cell(value_54)
        value_56 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_56 = value_56._value if not value_56._state else value_56.get()
        def value_57():
            def invoke():
                return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5(state)
            def clone():
                return value_57()
            return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5), (state, ))
        value_58 = value_57()
        value_59 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "normalizeServiceName", value_56, "normalizeServiceName_11505", value_58, True)
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60], 12)
        local_t2p_l361_5f6d7b4964_61 = _Cell(value_61)
        value_63 = local_t2p_l361_5f6d7b4964_61
        return value_63
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d = False
def fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d(state, local_t2p_l419_2e543eb58d_0, local_t2p_l420_2323411c5e_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d"
    if not _by_value:
        local_t2p_l420_2323411c5e_1 = local_t2p_l420_2323411c5e_1._value if not local_t2p_l420_2323411c5e_1._state else local_t2p_l420_2323411c5e_1.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "values", False, True)
        local_t2p_l421_8683cd7679_3 = value_3
        value_5 = local_t2p_l421_8683cd7679_3
        value_6 = _Vector([], 0)
        local_t2p_l422_e0d8907585_6 = _Cell(value_6)
        value_8 = local_t2p_l422_e0d8907585_6
        value_9 = local_t2p_l420_2323411c5e_1
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "map", True)
        local_t2p_l423_fc274b76e1_10 = value_10
        value_12 = local_t2p_l423_fc274b76e1_10
        value_13 = "values"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l424_7b20a309d4_15 = value_15
        value_17 = local_t2p_l423_fc274b76e1_10
        value_18 = local_t2p_l424_7b20a309d4_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l425_ecf64a3b95_19 = value_19
        value_21 = local_t2p_l425_ecf64a3b95_19
        value_22 = local_t2p_l423_fc274b76e1_10
        value_23 = local_t2p_l424_7b20a309d4_15
        value_24 = _Vector([], 0)
        local_t2p_l426_7af04a8f4d_24 = _Cell(value_24)
        value_26 = local_t2p_l426_7af04a8f4d_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_27, True)
        value_29 = value_28
        value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_8, value_29, True)
        value_31 = local_t2p_l422_e0d8907585_6
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_32, True)
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_5, value_33, True)
        value_35 = local_t2p_l420_2323411c5e_1
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "map", True)
        local_t2p_l427_7597dba74e_36 = value_36
        value_38 = local_t2p_l427_7597dba74e_36
        value_39 = "clear"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l428_bb839307d8_41 = value_41
        value_43 = local_t2p_l427_7597dba74e_36
        value_44 = local_t2p_l428_bb839307d8_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l429_566fb868c4_45 = value_45
        value_47 = local_t2p_l429_566fb868c4_45
        value_48 = local_t2p_l427_7597dba74e_36
        value_49 = local_t2p_l428_bb839307d8_41
        value_50 = _Vector([], 0)
        local_t2p_l430_688a88d892_50 = _Cell(value_50)
        value_52 = local_t2p_l430_688a88d892_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_53, True)
        value_55 = value_54
        value_56 = local_t2p_l421_8683cd7679_3
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
        local_t2p_l431_a3c7a6ae7b_57 = value_57
        value_59 = local_t2p_l431_a3c7a6ae7b_57
        value_60 = "reverse"
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
        value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_59, value_61, True)
        local_t2p_l432_a407c87dff_62 = value_62
        value_64 = local_t2p_l431_a3c7a6ae7b_57
        value_65 = local_t2p_l432_a407c87dff_62
        value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_65, True)
        local_t2p_l433_9754cc4ce1_66 = value_66
        value_68 = local_t2p_l433_9754cc4ce1_66
        value_69 = local_t2p_l431_a3c7a6ae7b_57
        value_70 = local_t2p_l432_a407c87dff_62
        value_71 = _Vector([], 0)
        local_t2p_l434_82ee72bd7a_71 = _Cell(value_71)
        value_73 = local_t2p_l434_82ee72bd7a_71
        value_74 = value_73
        value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_68, value_69, value_70, value_74, True)
        value_76 = value_75
        return value_76
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_77
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1"
    if not _by_value:
        local_t2p_l435_db9aa165d2_0 = local_t2p_l435_db9aa165d2_0._value if not local_t2p_l435_db9aa165d2_0._state else local_t2p_l435_db9aa165d2_0.get()
        local_t2p_l436_f9299e6a57_1 = local_t2p_l436_f9299e6a57_1._value if not local_t2p_l436_f9299e6a57_1._state else local_t2p_l436_f9299e6a57_1.get()
    try:
        value_4 = local_t2p_l435_db9aa165d2_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l436_f9299e6a57_1
        value_7 = fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712 = False
def fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712(state, local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712"
    if not _by_value:
        local_t2p_l448_5962b1b3fa_1 = local_t2p_l448_5962b1b3fa_1._value if not local_t2p_l448_5962b1b3fa_1._state else local_t2p_l448_5962b1b3fa_1.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l449_a4336b834a_3 = _Cell(value_3)
        value_5 = local_t2p_l449_a4336b834a_3
        value_6 = local_t2p_l448_5962b1b3fa_1
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_5, value_6, True)
        value_8 = local_t2p_l449_a4336b834a_3
        value_9 = value_8
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_9, True)
        return value_10
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289"
    if not _by_value:
        local_t2p_l522_60f1e343f3_0 = local_t2p_l522_60f1e343f3_0._value if not local_t2p_l522_60f1e343f3_0._state else local_t2p_l522_60f1e343f3_0.get()
        local_t2p_l523_dc52ff6926_1 = local_t2p_l523_dc52ff6926_1._value if not local_t2p_l523_dc52ff6926_1._state else local_t2p_l523_dc52ff6926_1.get()
        local_t2p_l525_a3d70e171d_3 = local_t2p_l525_a3d70e171d_3._value if not local_t2p_l525_a3d70e171d_3._state else local_t2p_l525_a3d70e171d_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289, unit_309c3ac679f3, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289 = True
    try:
        value_5 = local_t2p_l523_dc52ff6926_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l525_a3d70e171d_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l522_60f1e343f3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l525_a3d70e171d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l525_a3d70e171d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_withProps_461_59dcffa41a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd(state, local_t2p_l572_9c6a68fa26_0, local_t2p_l573_faea95a5e7_1, local_t2p_l574_0796ad2be3_2, local_t2p_l575_47f4bb310b_3, local_t2p_l576_40d0b7954d_4, local_t2p_l577_ad277bd12b_5, local_t2p_l578_3cf192e1e4_6, local_t2p_l579_5663c96628_7, local_t2p_l580_2e3b90f1e5_8, local_t2p_l581_a21ccbd132_9, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd"
    if not _by_value:
        local_t2p_l572_9c6a68fa26_0 = local_t2p_l572_9c6a68fa26_0._value if not local_t2p_l572_9c6a68fa26_0._state else local_t2p_l572_9c6a68fa26_0.get()
        local_t2p_l573_faea95a5e7_1 = local_t2p_l573_faea95a5e7_1._value if not local_t2p_l573_faea95a5e7_1._state else local_t2p_l573_faea95a5e7_1.get()
        local_t2p_l574_0796ad2be3_2 = local_t2p_l574_0796ad2be3_2._value if not local_t2p_l574_0796ad2be3_2._state else local_t2p_l574_0796ad2be3_2.get()
        local_t2p_l575_47f4bb310b_3 = local_t2p_l575_47f4bb310b_3._value if not local_t2p_l575_47f4bb310b_3._state else local_t2p_l575_47f4bb310b_3.get()
        local_t2p_l579_5663c96628_7 = local_t2p_l579_5663c96628_7._value if not local_t2p_l579_5663c96628_7._state else local_t2p_l579_5663c96628_7.get()
        local_t2p_l580_2e3b90f1e5_8 = local_t2p_l580_2e3b90f1e5_8._value if not local_t2p_l580_2e3b90f1e5_8._state else local_t2p_l580_2e3b90f1e5_8.get()
        local_t2p_l581_a21ccbd132_9 = local_t2p_l581_a21ccbd132_9._value if not local_t2p_l581_a21ccbd132_9._state else local_t2p_l581_a21ccbd132_9.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd, unit_2f7f16dcf2c4, unit_309c3ac679f3, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5b26a7a07153, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ada3219970d7, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e747652a7159, unit_eb829ee37b31, unit_f0446fde00dd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_a as unit_ada3219970d7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_6 as unit_f0446fde00dd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "associated", False, True)
        local_t2p_l582_9d7e92cd4c_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "shadow", True, True)
        local_t2p_l583_86a49d153c_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerValue", True, True)
        local_t2p_l584_57f02854f9_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
        local_t2p_l585_ac66cdd81c_17 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerTracker", False, True)
        local_t2p_l586_d888c7611e_19 = value_19
        value_21 = local_t2p_l580_2e3b90f1e5_8
        value_22 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, "symbols", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "original", True)
        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_24, True)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_29 = local_t2p_l579_5663c96628_7
            return value_29
        else:
            pass
        value_30 = local_t2p_l580_2e3b90f1e5_8
        value_31 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_31, "symbols", True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "caller", True)
        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_30, value_33, True)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_38 = local_t2p_l574_0796ad2be3_2
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
            return value_39
        else:
            pass
        value_40 = local_t2p_l580_2e3b90f1e5_8
        value_41 = local_t2p_l573_faea95a5e7_1
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "property", True)
        value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_40, value_42, True)
        value_44 = value_43
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
        if value_46:
            value_47 = local_t2p_l575_47f4bb310b_3
            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
            return value_48
        else:
            pass
        value_49 = local_t2p_l580_2e3b90f1e5_8
        value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_49, True)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = "symbol"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_52, value_54, True)
        value_56 = value_55
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
        if value_58:
            value_59 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l587_ef53ba7415_59 = value_59
            value_61 = local_t2p_l587_ef53ba7415_59
            value_62 = "get"
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
            local_t2p_l588_bc059e6636_64 = value_64
            value_66 = local_t2p_l587_ef53ba7415_59
            value_67 = local_t2p_l588_bc059e6636_64
            value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
            local_t2p_l589_4a5b73129b_68 = value_68
            value_70 = local_t2p_l589_4a5b73129b_68
            value_71 = local_t2p_l587_ef53ba7415_59
            value_72 = local_t2p_l588_bc059e6636_64
            value_73 = local_t2p_l579_5663c96628_7
            value_74 = _Cell(value_73)
            value_75 = local_t2p_l580_2e3b90f1e5_8
            value_76 = _Cell(value_75)
            value_77 = local_t2p_l581_a21ccbd132_9
            value_78 = _Cell(value_77)
            value_79 = _Vector([value_74, value_76, value_78], 3)
            local_t2p_l590_c8a82b8591_79 = _Cell(value_79)
            value_81 = local_t2p_l590_c8a82b8591_79
            value_82 = value_81
            value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_82, True)
            value_84 = value_83
            return value_84
        else:
            pass
        value_85 = local_t2p_l582_9d7e92cd4c_11
        value_86 = local_t2p_l573_faea95a5e7_1
        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, "associate", True)
        local_t2p_l591_f4ccb114d8_87 = value_87
        value_89 = local_t2p_l591_f4ccb114d8_87
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_89, True)
        if value_90:
            def value_92():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_92()
                return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c), (state, ))
            value_93 = value_92()
            value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:11505", "normalizeServiceName", 1.0, "", True, True, value_93, True)
            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_96 = ""
            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
            value_98 = local_t2p_l573_faea95a5e7_1
            value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "associate", True)
            value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_99, True)
            value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_97, value_100, True)
            value_102 = ":"
            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
            value_104 = local_t2p_l580_2e3b90f1e5_8
            value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_104, True)
            value_106 = ""
            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
            value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_105, value_107, True)
            value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_103, value_108, True)
            value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_101, value_109, True)
            value_111 = _Cell(value_110)
            value_112 = _Vector([value_111], 1)
            local_t2p_l592_8741627745_112 = _Cell(value_112)
            value_114 = local_t2p_l592_8741627745_112
            value_115 = value_114
            value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_94, value_95, value_115, "normalizeServiceName", True, True)
            value_91 = value_116
        else:
            value_117 = local_t2p_l591_f4ccb114d8_87
            value_91 = value_117
        value_118 = value_91
        value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_118, True)
        value_120 = local_t2p_l582_9d7e92cd4c_11
        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
        local_t2p_l593_49880a0aff_121 = value_121
        value_123 = local_t2p_l593_49880a0aff_121
        value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_123, True)
        if value_124:
            value_126 = local_t2p_l575_47f4bb310b_3
            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
            value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_127, "reflect", True)
            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_128, "props", True)
            value_130 = local_t2p_l582_9d7e92cd4c_11
            value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
            value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_129, value_131, True)
            value_125 = value_132
        else:
            value_133 = local_t2p_l593_49880a0aff_121
            value_125 = value_133
        value_134 = value_125
        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_134, True)
        if value_135:
            value_136 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l594_2eb9e74e20_136 = value_136
            value_138 = local_t2p_l594_2eb9e74e20_136
            value_139 = "get"
            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
            value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_138, value_140, True)
            local_t2p_l595_702cd2a90c_141 = value_141
            value_143 = local_t2p_l594_2eb9e74e20_136
            value_144 = local_t2p_l595_702cd2a90c_141
            value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_143, value_144, True)
            local_t2p_l596_a29b823e1a_145 = value_145
            value_147 = local_t2p_l596_a29b823e1a_145
            value_148 = local_t2p_l594_2eb9e74e20_136
            value_149 = local_t2p_l595_702cd2a90c_141
            value_150 = local_t2p_l572_9c6a68fa26_0
            value_151 = _Cell(value_150)
            value_152 = local_t2p_l582_9d7e92cd4c_11
            value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152, True)
            value_154 = _Cell(value_153)
            def value_155():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_155()
                return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193), (state, ))
            value_156 = value_155()
            value_157 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:5118", "withProp", 3.0, "", True, True, value_156, True)
            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_159 = local_t2p_l572_9c6a68fa26_0
            value_160 = _Cell(value_159)
            value_161 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
            value_161 = value_161._value if not value_161._state else value_161.get()
            value_162 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_161, "symbols", True)
            value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_162, "receiver", True)
            value_164 = _Cell(value_163)
            value_165 = local_t2p_l581_a21ccbd132_9
            value_166 = _Cell(value_165)
            value_167 = _Vector([value_160, value_164, value_166], 3)
            local_t2p_l597_1c17ea01e4_167 = _Cell(value_167)
            value_169 = local_t2p_l597_1c17ea01e4_167
            value_170 = value_169
            value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_157, value_158, value_170, "withProp", True, True)
            value_172 = _Cell(value_171)
            value_173 = _Vector([value_151, value_154, value_172], 3)
            local_t2p_l598_9c43c683aa_173 = _Cell(value_173)
            value_175 = local_t2p_l598_9c43c683aa_173
            value_176 = value_175
            value_177 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_147, value_148, value_149, value_176, True)
            value_178 = value_177
            return value_178
        else:
            pass
        value_179 = local_t2p_l583_86a49d153c_13
        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_179, value_180, True)
        value_182 = local_t2p_l584_57f02854f9_15
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_182, value_183, True)
        value_185 = local_t2p_l585_ac66cdd81c_17
        def value_186():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_186()
            return _Function(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0, invoke, clone, state._function_code(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0), (state, ))
        value_187 = value_186()
        value_188 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:3888", "getPropertyDescriptor", 2.0, "", True, True, value_187, True)
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_190 = local_t2p_l579_5663c96628_7
        value_191 = _Cell(value_190)
        value_192 = local_t2p_l580_2e3b90f1e5_8
        value_193 = _Cell(value_192)
        value_194 = _Vector([value_191, value_193], 2)
        local_t2p_l599_5709d435a3_194 = _Cell(value_194)
        value_196 = local_t2p_l599_5709d435a3_194
        value_197 = value_196
        value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_188, value_189, value_197, "getPropertyDescriptor", True, True)
        value_199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_185, value_198, True)
        value_200 = local_t2p_l585_ac66cdd81c_17
        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
        local_t2p_l600_fe6a3b0fe8_201 = value_201
        value_203 = local_t2p_l600_fe6a3b0fe8_201
        value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_203, True)
        if value_204:
            value_206 = local_t2p_l585_ac66cdd81c_17
            value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206, True)
            value_208 = "value"
            value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
            value_210 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_207, value_209, True)
            value_211 = value_210
            value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_211,))
            value_205 = value_212
        else:
            value_213 = local_t2p_l600_fe6a3b0fe8_201
            value_205 = value_213
        value_214 = value_205
        value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_214, True)
        if value_215:
            value_216 = local_t2p_l585_ac66cdd81c_17
            value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216, True)
            value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_217, "value", True)
            local_t2p_l601_17bd24895f_218 = value_218
            value_220 = local_t2p_l584_57f02854f9_15
            value_221 = local_t2p_l601_17bd24895f_218
            value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_220, value_221, True)
            value_223 = local_t2p_l601_17bd24895f_218
            value_224 = value_223
            value_225 = value_224
        else:
            def value_226():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_226()
                return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
            value_227 = value_226()
            value_228 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:5305", "createShadow", 4.0, "", True, True, value_227, True)
            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_230 = local_t2p_l575_47f4bb310b_3
            value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230, True)
            value_232 = _Cell(value_231)
            value_233 = local_t2p_l579_5663c96628_7
            value_234 = _Cell(value_233)
            value_235 = local_t2p_l573_faea95a5e7_1
            value_236 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_235, "property", True)
            value_237 = _Cell(value_236)
            value_238 = local_t2p_l581_a21ccbd132_9
            value_239 = _Cell(value_238)
            value_240 = _Vector([value_232, value_234, value_237, value_239], 4)
            local_t2p_l602_35ad8f350d_240 = _Cell(value_240)
            value_242 = local_t2p_l602_35ad8f350d_240
            value_243 = value_242
            value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_228, value_229, value_243, "createShadow", True, True)
            local_t2p_l603_659002e41b_244 = value_244
            value_246 = local_t2p_l583_86a49d153c_13
            value_247 = local_t2p_l603_659002e41b_244
            value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_246, value_247, True)
            value_249 = local_t2p_l603_659002e41b_244
            value_250 = value_249
            value_251 = value_250
            value_252 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l604_5c73495b6a_252 = value_252
            value_254 = local_t2p_l604_5c73495b6a_252
            value_255 = "get"
            value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
            value_257 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_254, value_256, True)
            local_t2p_l605_f3210bc4db_257 = value_257
            value_259 = local_t2p_l604_5c73495b6a_252
            value_260 = local_t2p_l605_f3210bc4db_257
            value_261 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_259, value_260, True)
            local_t2p_l606_548bfca67e_261 = value_261
            value_263 = local_t2p_l606_548bfca67e_261
            value_264 = local_t2p_l604_5c73495b6a_252
            value_265 = local_t2p_l605_f3210bc4db_257
            value_266 = local_t2p_l579_5663c96628_7
            value_267 = _Cell(value_266)
            value_268 = local_t2p_l580_2e3b90f1e5_8
            value_269 = _Cell(value_268)
            value_270 = local_t2p_l583_86a49d153c_13
            value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270, True)
            value_272 = _Cell(value_271)
            value_273 = _Vector([value_267, value_269, value_272], 3)
            local_t2p_l607_d1388aeabe_273 = _Cell(value_273)
            value_275 = local_t2p_l607_d1388aeabe_273
            value_276 = value_275
            value_277 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_263, value_264, value_265, value_276, True)
            value_278 = value_277
            local_t2p_l608_0813a5c274_278 = value_278
            value_280 = local_t2p_l584_57f02854f9_15
            value_281 = local_t2p_l608_0813a5c274_278
            value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_280, value_281, True)
            value_283 = local_t2p_l608_0813a5c274_278
            value_284 = value_283
            value_285 = value_284
        value_286 = local_t2p_l586_d888c7611e_19
        value_287 = local_t2p_l584_57f02854f9_15
        value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287, True)
        local_t2p_l609_8eb6f84026_288 = value_288
        value_290 = local_t2p_l609_8eb6f84026_288
        value_291 = value_290.tag
        value_292 = value_291 == 0
        value_293 = value_292
        if not value_292:
            value_294 = local_t2p_l609_8eb6f84026_288
            value_295 = value_294.tag
            value_296 = value_295 == 1
            value_293 = value_296
        if value_293:
            value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_297 = value_298
        else:
            value_299 = local_t2p_l609_8eb6f84026_288
            value_300 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
            value_300 = value_300._value if not value_300._state else value_300.get()
            value_301 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_300, "symbols", True)
            value_302 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_301, "tracker", True)
            value_303 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_299, value_302, True)
            value_297 = value_303
        value_304 = value_297
        value_305 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_286, value_304, True)
        value_306 = local_t2p_l586_d888c7611e_19
        value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306, True)
        value_308 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_307, True)
        if value_308:
            def value_309():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_309()
                return _Function(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce, invoke, clone, state._function_code(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce), (state, ))
            value_310 = value_309()
            value_311 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:6178", "createTraceable", 3.0, "", True, True, value_310, True)
            value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_313 = local_t2p_l575_47f4bb310b_3
            value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313, True)
            value_315 = _Cell(value_314)
            value_316 = local_t2p_l584_57f02854f9_15
            value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_316, True)
            value_318 = _Cell(value_317)
            value_319 = local_t2p_l586_d888c7611e_19
            value_320 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_319, True)
            value_321 = _Cell(value_320)
            value_322 = _Vector([value_315, value_318, value_321], 3)
            local_t2p_l610_8fcb7e5587_322 = _Cell(value_322)
            value_324 = local_t2p_l610_8fcb7e5587_322
            value_325 = value_324
            value_326 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_311, value_312, value_325, "createTraceable", True, True)
            return value_326
        else:
            value_327 = local_t2p_l573_faea95a5e7_1
            value_328 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_327, "noShadow", True)
            value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_328, True)
            value_330 = not (value_329)
            value_331 = value_330
            value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_331,))
            local_t2p_l611_023b6f0a0f_332 = value_332
            value_334 = local_t2p_l611_023b6f0a0f_332
            value_335 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_334, True)
            if value_335:
                value_337 = local_t2p_l584_57f02854f9_15
                value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337, True)
                value_339 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_338, True)
                value_340 = value_339
                value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_340,))
                value_342 = "function"
                value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_342,))
                value_344 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_341, value_343, True)
                value_345 = value_344
                value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_345,))
                value_336 = value_346
            else:
                value_347 = local_t2p_l611_023b6f0a0f_332
                value_336 = value_347
            value_348 = value_336
            value_349 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_348, True)
            if value_349:
                value_350 = local_t2p_l583_86a49d153c_13
                value_351 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_350, "shadow", True)
                local_t2p_l612_762577214f_351 = value_351
                value_353 = local_t2p_l612_762577214f_351
                value_354 = value_353.tag
                value_355 = value_354 == 0
                value_356 = value_355
                if not value_355:
                    value_357 = local_t2p_l612_762577214f_351
                    value_358 = value_357.tag
                    value_359 = value_358 == 1
                    value_356 = value_359
                if value_356:
                    def value_361():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_361()
                        return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
                    value_362 = value_361()
                    value_363 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:5305", "createShadow", 4.0, "", True, True, value_362, True)
                    value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_365 = local_t2p_l575_47f4bb310b_3
                    value_366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_365, True)
                    value_367 = _Cell(value_366)
                    value_368 = local_t2p_l579_5663c96628_7
                    value_369 = _Cell(value_368)
                    value_370 = local_t2p_l573_faea95a5e7_1
                    value_371 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_370, "property", True)
                    value_372 = _Cell(value_371)
                    value_373 = local_t2p_l581_a21ccbd132_9
                    value_374 = _Cell(value_373)
                    value_375 = _Vector([value_367, value_369, value_372, value_374], 4)
                    local_t2p_l613_d8b1291d46_375 = _Cell(value_375)
                    value_377 = local_t2p_l613_d8b1291d46_375
                    value_378 = value_377
                    value_379 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_363, value_364, value_378, "createShadow", True, True)
                    local_t2p_l614_a15f3c9119_379 = value_379
                    value_381 = local_t2p_l583_86a49d153c_13
                    value_382 = local_t2p_l614_a15f3c9119_379
                    value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_381, value_382, True)
                    value_384 = local_t2p_l614_a15f3c9119_379
                    value_385 = value_384
                    value_360 = value_385
                else:
                    value_386 = local_t2p_l612_762577214f_351
                    value_360 = value_386
                value_387 = value_360
                value_388 = value_387
                def value_389():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_389()
                    return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820), (state, ))
                value_390 = value_389()
                value_391 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:5693", "createShadowMethod", 4.0, "", True, True, value_390, True)
                value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_393 = local_t2p_l575_47f4bb310b_3
                value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393, True)
                value_395 = _Cell(value_394)
                value_396 = local_t2p_l584_57f02854f9_15
                value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396, True)
                value_398 = _Cell(value_397)
                value_399 = local_t2p_l581_a21ccbd132_9
                value_400 = _Cell(value_399)
                value_401 = local_t2p_l583_86a49d153c_13
                value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401, True)
                value_403 = _Cell(value_402)
                value_404 = _Vector([value_395, value_398, value_400, value_403], 4)
                local_t2p_l615_35d3ad9da5_404 = _Cell(value_404)
                value_406 = local_t2p_l615_35d3ad9da5_404
                value_407 = value_406
                value_408 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_391, value_392, value_407, "createShadowMethod", True, True)
                return value_408
            else:
                value_409 = local_t2p_l584_57f02854f9_15
                value_410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_409, True)
                return value_410
        value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_411
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2(state, local_t2p_l660_4f8a1c8e3f_0, local_t2p_l661_e945fede9b_1, local_t2p_l662_a458eb8ed8_2, local_t2p_l663_97fcd78a94_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2"
    if not _by_value:
        local_t2p_l660_4f8a1c8e3f_0 = local_t2p_l660_4f8a1c8e3f_0._value if not local_t2p_l660_4f8a1c8e3f_0._state else local_t2p_l660_4f8a1c8e3f_0.get()
        local_t2p_l661_e945fede9b_1 = local_t2p_l661_e945fede9b_1._value if not local_t2p_l661_e945fede9b_1._state else local_t2p_l661_e945fede9b_1.get()
        local_t2p_l663_97fcd78a94_3 = local_t2p_l663_97fcd78a94_3._value if not local_t2p_l663_97fcd78a94_3._state else local_t2p_l663_97fcd78a94_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2 = True
    try:
        value_5 = local_t2p_l661_e945fede9b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l663_97fcd78a94_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l660_4f8a1c8e3f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l663_97fcd78a94_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l663_97fcd78a94_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l663_97fcd78a94_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l663_97fcd78a94_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442, unit_0173f15dd311, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85, invoke, clone, state._function_code(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:3281", "joinPrototype", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
