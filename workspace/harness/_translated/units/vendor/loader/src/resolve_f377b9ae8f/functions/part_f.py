# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_findScope_1_25b68c5dd1 = False
def fn_vendor_loader_src_resolve_ts_findScope_1_25b68c5dd1(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3):
    "Generated function: fn_vendor_loader_src_resolve_ts_findScope_1_25b68c5dd1"
    global _linked_fn_vendor_loader_src_resolve_ts_findScope_1_25b68c5dd1, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_findScope_1_25b68c5dd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_findScope_1_25b68c5dd1 = True
    try:
        while True:
            value_5 = True
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_5,))
            value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
            value_8 = value_7
            if not value_8:
                break
            try:
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parent", False, True)
                local_t2p_l12_ce5cecb714_9 = value_9
                value_11 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
                value_11 = value_11._value if not value_11._state else value_11.get()
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_11, "default", "fs", True)
                local_t2p_l13_7c5e0b83ce_12 = value_12
                value_14 = local_t2p_l13_7c5e0b83ce_12
                value_15 = "existsSync"
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
                local_t2p_l14_1e0578a88a_17 = value_17
                value_19 = local_t2p_l13_7c5e0b83ce_12
                value_20 = local_t2p_l14_1e0578a88a_17
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
                local_t2p_l15_c11a0aeb31_21 = value_21
                value_23 = local_t2p_l15_c11a0aeb31_21
                value_24 = local_t2p_l13_7c5e0b83ce_12
                value_25 = local_t2p_l14_1e0578a88a_17
                value_26 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_26, "default", "path", True)
                local_t2p_l16_0ee134e0ea_27 = value_27
                value_29 = local_t2p_l16_0ee134e0ea_27
                value_30 = "join"
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
                local_t2p_l17_abcbcd630c_32 = value_32
                value_34 = local_t2p_l16_0ee134e0ea_27
                value_35 = local_t2p_l17_abcbcd630c_32
                value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
                local_t2p_l18_8601e4b9fd_36 = value_36
                value_38 = local_t2p_l18_8601e4b9fd_36
                value_39 = local_t2p_l16_0ee134e0ea_27
                value_40 = local_t2p_l17_abcbcd630c_32
                value_41 = local_t2p_l11_3de17e38ad_3._value if not local_t2p_l11_3de17e38ad_3._state else local_t2p_l11_3de17e38ad_3.get()
                value_42 = _Cell(value_41)
                value_43 = "package.json"
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                value_45 = _Cell(value_44)
                value_46 = _Vector([value_42, value_45], 2)
                local_t2p_l19_4c1a73dcb3_46 = _Cell(value_46)
                value_48 = local_t2p_l19_4c1a73dcb3_46
                value_49 = value_48
                value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_49, True)
                value_51 = value_50
                value_52 = _Cell(value_51)
                value_53 = _Vector([value_52], 1)
                local_t2p_l20_414de710bd_53 = _Cell(value_53)
                value_55 = local_t2p_l20_414de710bd_53
                value_56 = value_55
                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_56, True)
                value_58 = value_57
                value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
                if value_59:
                    value_60 = local_t2p_l11_3de17e38ad_3._value if not local_t2p_l11_3de17e38ad_3._state else local_t2p_l11_3de17e38ad_3.get()
                    return value_60
                else:
                    pass
                value_61 = local_t2p_l12_ce5cecb714_9
                value_62 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
                value_62 = value_62._value if not value_62._state else value_62.get()
                value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_62, "default", "path", True)
                local_t2p_l21_5df930dc86_63 = value_63
                value_65 = local_t2p_l21_5df930dc86_63
                value_66 = "dirname"
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
                local_t2p_l22_ac72df1520_68 = value_68
                value_70 = local_t2p_l21_5df930dc86_63
                value_71 = local_t2p_l22_ac72df1520_68
                value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
                local_t2p_l23_70c7383ef8_72 = value_72
                value_74 = local_t2p_l23_70c7383ef8_72
                value_75 = local_t2p_l21_5df930dc86_63
                value_76 = local_t2p_l22_ac72df1520_68
                value_77 = local_t2p_l11_3de17e38ad_3._value if not local_t2p_l11_3de17e38ad_3._state else local_t2p_l11_3de17e38ad_3.get()
                value_78 = _Cell(value_77)
                value_79 = _Vector([value_78], 1)
                local_t2p_l24_80c640f929_79 = _Cell(value_79)
                value_81 = local_t2p_l24_80c640f929_79
                value_82 = value_81
                value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_82, True)
                value_84 = value_83
                value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_84, True)
                value_86 = local_t2p_l12_ce5cecb714_9
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
                value_88 = local_t2p_l11_3de17e38ad_3._value if not local_t2p_l11_3de17e38ad_3._state else local_t2p_l11_3de17e38ad_3.get()
                value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_87, value_88, True)
                value_90 = value_89
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
                if value_92:
                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_93
                else:
                    pass
                value_94 = local_t2p_l12_ce5cecb714_9
                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
                local_t2p_l25_e68f9c066f_95 = value_95
                value_97 = local_t2p_l25_e68f9c066f_95
                local_t2p_l11_3de17e38ad_3._value = value_97
                local_t2p_l11_3de17e38ad_3._state = 0
                value_98 = local_t2p_l25_e68f9c066f_95
                value_99 = value_98
                value_100 = value_99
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
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_101
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_createResol_0302d2b2b1 = False
def fn_vendor_loader_src_resolve_ts_createResol_0302d2b2b1(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_resolve_ts_createResol_0302d2b2b1"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
    global _linked_fn_vendor_loader_src_resolve_ts_createResol_0302d2b2b1, unit_51fda80c043a, unit_6054ff1ac67d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_createResol_0302d2b2b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_1 as unit_6054ff1ac67d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_createResol_0302d2b2b1 = True
    try:
        value_3 = local_t2p_l51_495981ac44_0
        value_4 = local_t2p_l52_4223434bf1_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_3, value_4, True)
        local_t2p_l53_5fc9cb59f5_5 = value_5
        value_7 = None
        try:
            try:
                value_9 = local_t2p_l53_5fc9cb59f5_5
                value_10 = local_t2p_l52_4223434bf1_1
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_9, "@t2:async:3604:3631:parameterInput", value_11, True)
                value_13 = local_t2p_l53_5fc9cb59f5_5
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_13, "baseUrl_3604", "baseUrl", True, True)
                value_15 = local_t2p_l53_5fc9cb59f5_5
                def value_16():
                    def invoke(argument0):
                        return unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_3_be8c6678e2(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_3_be8c6678e2, invoke, clone, state._function_code(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_3_be8c6678e2), (state, ))
                value_17 = value_16()
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_15, value_17, True)
                raise _Return(value_18)
            except _Thrown as value_8:
                if value_8.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l54_0591951947_18 = _Cell(value_8.value)
                    value_20 = local_t2p_l53_5fc9cb59f5_5
                    value_21 = local_t2p_l54_0591951947_18._value if not local_t2p_l54_0591951947_18._state else local_t2p_l54_0591951947_18.get()
                    value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_20, value_21, True)
                    value_23 = local_t2p_l53_5fc9cb59f5_5
                    value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_23, True)
                    raise _Return(value_24)
                else:
                    raise
        except BaseException as value_8:
            value_7 = value_8
        if not isinstance(value_7, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_7):
                    pass
            except BaseException as value_8:
                value_7 = value_8
        if value_7 is not None:
            raise value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_module__3d2e714c3c = False
def fn_vendor_loader_src_resolve_ts_t2p_module__3d2e714c3c(state) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__3d2e714c3c"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__3d2e714c3c, unit_18fc1bd940ca, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__3d2e714c3c:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__3d2e714c3c = True
    try:
        value_1 = state.global_vendor_loader_src_resolve_ts_HELPER_FILE_e530b8246e
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l55_88de113ff7_2 = value_2
        value_4 = local_t2p_l55_88de113ff7_2
        value_5 = "# created by cordis automatically\n*\n"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, ".gitignore", value_6, True)
        value_8 = local_t2p_l55_88de113ff7_2
        value_9 = "export default (specifier) => import.meta.resolve(specifier)\n"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "resolve.mjs", value_10, True)
        value_12 = local_t2p_l55_88de113ff7_2
        value_13 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_13, True)
        value_15 = state.global_vendor_loader_src_resolve_ts_cache_868___12981c984a
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l56_3eec12e389_16 = value_16
        value_18 = local_t2p_l56_3eec12e389_16
        value_19 = "create"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
        local_t2p_l57_b6d032597d_21 = value_21
        value_23 = local_t2p_l56_3eec12e389_16
        value_24 = local_t2p_l57_b6d032597d_21
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
        local_t2p_l58_6c79e4146d_25 = value_25
        value_27 = local_t2p_l58_6c79e4146d_25
        value_28 = local_t2p_l56_3eec12e389_16
        value_29 = local_t2p_l57_b6d032597d_21
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l59_1390630493_32 = _Cell(value_32)
        value_34 = local_t2p_l59_1390630493_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_35, True)
        value_37 = value_36
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_37, True)
        value_39 = state.global_vendor_loader_src_resolve_ts_RENAME_RETR_5b984a2e08
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = 10.0
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_41, True)
        value_43 = state.global_vendor_loader_src_resolve_ts_RENAME_BACK_387258543d
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = 20.0
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_45, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_7a874cd5be = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_7a874cd5be(state, local_t2p_l123_b768544202_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_7a874cd5be"
    if not _by_value:
        local_t2p_l123_b768544202_0 = local_t2p_l123_b768544202_0._value if not local_t2p_l123_b768544202_0._state else local_t2p_l123_b768544202_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_7a874cd5be, unit_a28d0c353178, unit_d0dc761b53e7
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_7a874cd5be:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_8 as unit_d0dc761b53e7
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_7a874cd5be = True
    try:
        value_2 = local_t2p_l123_b768544202_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb(state, value_2, "attempt_2349", True)
        value_4 = local_t2p_l123_b768544202_0
        def value_5():
            def invoke(argument0):
                return unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a, invoke, clone, state._function_code(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_bb101bd07c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_bb101bd07c(state, local_t2p_l124_90f030d837_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_bb101bd07c"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_bb101bd07c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_bb101bd07c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_bb101bd07c = True
    try:
        value_2 = local_t2p_l124_90f030d837_0
        value_3 = local_t2p_l124_90f030d837_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "attempt_2349", value_4, True)
        value_6 = local_t2p_l124_90f030d837_0
        def value_7():
            def invoke(argument0):
                return fn_vendor_loader_src_resolve_ts_t2p_async_1_7a874cd5be(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_vendor_loader_src_resolve_ts_t2p_async_1_7a874cd5be, invoke, clone, state._function_code(fn_vendor_loader_src_resolve_ts_t2p_async_1_7a874cd5be), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4dd6b10775 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_4dd6b10775(state, local_t2p_l128_3a025aedb1_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_4dd6b10775"
    if not _by_value:
        local_t2p_l128_3a025aedb1_0 = local_t2p_l128_3a025aedb1_0._value if not local_t2p_l128_3a025aedb1_0._state else local_t2p_l128_3a025aedb1_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4dd6b10775, unit_51fda80c043a, unit_5301c8d9a58b, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4dd6b10775:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_c as unit_5301c8d9a58b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4dd6b10775 = True
    try:
        value_2 = local_t2p_l128_3a025aedb1_0
        value_3 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_3, "default", "fsPromises", True)
        local_t2p_l129_56603719a4_4 = value_4
        value_6 = local_t2p_l129_56603719a4_4
        value_7 = "writeFile"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l130_57da4bd172_9 = value_9
        value_11 = local_t2p_l129_56603719a4_4
        value_12 = local_t2p_l130_57da4bd172_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l131_8161343142_13 = value_13
        value_15 = local_t2p_l131_8161343142_13
        value_16 = local_t2p_l129_56603719a4_4
        value_17 = local_t2p_l130_57da4bd172_9
        value_18 = local_t2p_l128_3a025aedb1_0
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "temp_2258", True)
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l128_3a025aedb1_0
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, "content_1860", True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_20, value_23], 2)
        local_t2p_l132_5f21fb8a24_24 = _Cell(value_24)
        value_26 = local_t2p_l132_5f21fb8a24_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_27, True)
        value_29 = value_28
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_29, True)
        value_31 = local_t2p_l128_3a025aedb1_0
        def value_32():
            def invoke(argument0):
                return unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_4d22ceb62e(state, _Cell(argument0))
            def clone():
                return value_32()
            return _Function(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_4d22ceb62e, invoke, clone, state._function_code(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_4d22ceb62e), (state, ))
        value_33 = value_32()
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_33, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0cfd1af65e = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_0cfd1af65e(state, local_t2p_l148_6d4368a803_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_0cfd1af65e"
    if not _by_value:
        local_t2p_l148_6d4368a803_0 = local_t2p_l148_6d4368a803_0._value if not local_t2p_l148_6d4368a803_0._state else local_t2p_l148_6d4368a803_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0cfd1af65e, unit_1353e05fb7b6, unit_51fda80c043a, unit_5301c8d9a58b, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0cfd1af65e:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_e as unit_1353e05fb7b6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_c as unit_5301c8d9a58b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0cfd1af65e = True
    try:
        value_2 = local_t2p_l148_6d4368a803_0
        value_3 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_3, "default", "fsPromises", True)
        local_t2p_l149_a3697c3e83_4 = value_4
        value_6 = local_t2p_l149_a3697c3e83_4
        value_7 = "readFile"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l150_e87f8ce08f_9 = value_9
        value_11 = local_t2p_l149_a3697c3e83_4
        value_12 = local_t2p_l150_e87f8ce08f_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l151_9fc4f6207a_13 = value_13
        value_15 = local_t2p_l151_9fc4f6207a_13
        value_16 = local_t2p_l149_a3697c3e83_4
        value_17 = local_t2p_l150_e87f8ce08f_9
        value_18 = local_t2p_l148_6d4368a803_0
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "filename_1842", True)
        value_20 = _Cell(value_19)
        value_21 = "utf8"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_20, value_23], 2)
        local_t2p_l152_3241db987f_24 = _Cell(value_24)
        value_26 = local_t2p_l152_3241db987f_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_27, True)
        value_29 = value_28
        local_t2p_l153_32630c5be0_29 = value_29
        value_31 = local_t2p_l153_32630c5be0_29
        value_32 = "catch"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l154_d6377fcd0c_34 = value_34
        value_36 = local_t2p_l153_32630c5be0_29
        value_37 = local_t2p_l154_d6377fcd0c_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l155_a896252f35_38 = value_38
        value_40 = local_t2p_l155_a896252f35_38
        value_41 = local_t2p_l153_32630c5be0_29
        value_42 = local_t2p_l154_d6377fcd0c_34
        def value_43():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_43()
            return _Function(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063, invoke, clone, state._function_code(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063), (state, ))
        value_44 = value_43()
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_44, True)
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_46], 1)
        local_t2p_l156_cfe87aebb9_47 = _Cell(value_47)
        value_49 = local_t2p_l156_cfe87aebb9_47
        value_50 = value_49
        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_50, True)
        value_52 = value_51
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_52, True)
        value_54 = local_t2p_l148_6d4368a803_0
        def value_55():
            def invoke(argument0):
                return unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_2f76239206(state, _Cell(argument0))
            def clone():
                return value_55()
            return _Function(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_2f76239206, invoke, clone, state._function_code(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_2f76239206), (state, ))
        value_56 = value_55()
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_54, value_56, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_9095ffd499 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_9095ffd499(state, local_t2p_l186_9ff616a9ae_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_9095ffd499"
    if not _by_value:
        local_t2p_l186_9ff616a9ae_0 = local_t2p_l186_9ff616a9ae_0._value if not local_t2p_l186_9ff616a9ae_0._state else local_t2p_l186_9ff616a9ae_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_9095ffd499, unit_8a72981b8541, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_9095ffd499:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_6 as unit_8a72981b8541
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_9095ffd499 = True
    try:
        value_2 = local_t2p_l186_9ff616a9ae_0
        def value_3():
            def invoke(argument0):
                return unit_8a72981b8541.fn_vendor_loader_src_resolve_ts_t2p_async_2_f244bb22c0(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_8a72981b8541.fn_vendor_loader_src_resolve_ts_t2p_async_2_f244bb22c0, invoke, clone, state._function_code(unit_8a72981b8541.fn_vendor_loader_src_resolve_ts_t2p_async_2_f244bb22c0), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_3acf0cd7c5 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_3acf0cd7c5(state, local_t2p_l251_ee109d0e5e_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_3acf0cd7c5"
    if not _by_value:
        local_t2p_l251_ee109d0e5e_0 = local_t2p_l251_ee109d0e5e_0._value if not local_t2p_l251_ee109d0e5e_0._state else local_t2p_l251_ee109d0e5e_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_3acf0cd7c5, unit_1353e05fb7b6, unit_46acd96066bc, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_3acf0cd7c5:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_e as unit_1353e05fb7b6
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_3acf0cd7c5 = True
    try:
        value_2 = local_t2p_l251_ee109d0e5e_0
        def value_3():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_3()
            return _Function(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2, invoke, clone, state._function_code(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2), (state, ))
        value_4 = value_3()
        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_resolve_ts:1609", "resolveScope", 1.0, "", True, True, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l251_ee109d0e5e_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "baseUrl_3604", True)
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l252_8ef0626be3_10 = _Cell(value_10)
        value_12 = local_t2p_l252_8ef0626be3_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_13, "resolveScope", True, True)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_14, True)
        value_16 = local_t2p_l251_ee109d0e5e_0
        def value_17():
            def invoke(argument0):
                return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_9be520c21c(state, _Cell(argument0))
            def clone():
                return value_17()
            return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_9be520c21c, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_9be520c21c), (state, ))
        value_18 = value_17()
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_18, True)
        return None
    except _Return as returned:
        return returned.value
