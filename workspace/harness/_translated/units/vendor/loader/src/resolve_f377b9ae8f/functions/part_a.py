# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_resolveScop_446ab55832 = False
def fn_vendor_loader_src_resolve_ts_resolveScop_446ab55832(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, local_t2p_l29_4c5d1997b2_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_resolve_ts_resolveScop_446ab55832"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_3 = local_t2p_l29_4c5d1997b2_3._value if not local_t2p_l29_4c5d1997b2_3._state else local_t2p_l29_4c5d1997b2_3.get()
    global _linked_fn_vendor_loader_src_resolve_ts_resolveScop_446ab55832, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_resolveScop_446ab55832:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_resolveScop_446ab55832 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dir", True, True)
        local_t2p_l30_f4b3324412_5 = value_5
        value_7 = local_t2p_l29_4c5d1997b2_3
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        value_9 = not (value_8)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_13)
        else:
            pass
        value_14 = local_t2p_l30_f4b3324412_5
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_15, True)
        value_17 = None
        try:
            try:
                def value_19():
                    nonlocal local_t2p_l29_4c5d1997b2_3
                    value_20 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
                    value_20 = value_20._value if not value_20._state else value_20.get()
                    value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_20, "default", "url", True)
                    local_t2p_l31_c45a39a612_21 = value_21
                    value_23 = local_t2p_l31_c45a39a612_21
                    value_24 = "fileURLToPath"
                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                    value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
                    local_t2p_l32_adacdc6612_26 = value_26
                    value_28 = local_t2p_l31_c45a39a612_21
                    value_29 = local_t2p_l32_adacdc6612_26
                    value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
                    local_t2p_l33_2273933e52_30 = value_30
                    value_32 = local_t2p_l33_2273933e52_30
                    value_33 = local_t2p_l31_c45a39a612_21
                    value_34 = local_t2p_l32_adacdc6612_26
                    value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "URL", True, True)
                    value_36 = "."
                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                    value_38 = _Cell(value_37)
                    value_39 = local_t2p_l29_4c5d1997b2_3
                    value_40 = _Cell(value_39)
                    value_41 = _Vector([value_38, value_40], 2)
                    local_t2p_l34_ff37ecc8ca_41 = _Cell(value_41)
                    value_43 = local_t2p_l34_ff37ecc8ca_41
                    value_44 = value_43
                    value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_35, value_44, True)
                    value_46 = _Cell(value_45)
                    value_47 = _Vector([value_46], 1)
                    local_t2p_l35_b2aa569bbd_47 = _Cell(value_47)
                    value_49 = local_t2p_l35_b2aa569bbd_47
                    value_50 = value_49
                    value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_50, True)
                    value_52 = value_51
                    return value_52
                value_53 = value_19()
                local_t2p_l36_817f2a98e4_53 = value_53
                value_55 = local_t2p_l30_f4b3324412_5
                value_56 = local_t2p_l36_817f2a98e4_53
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_55, value_56, True)
                value_58 = local_t2p_l36_817f2a98e4_53
                value_59 = value_58
                value_60 = value_59
            except _Thrown as value_18:
                if value_18.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l37_91a9f6584d_60 = _Cell(value_18.value)
                    value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    raise _Return(value_62)
                else:
                    raise
        except BaseException as value_18:
            value_17 = value_18
        if not isinstance(value_17, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_17):
                    pass
            except BaseException as value_18:
                value_17 = value_18
        if value_17 is not None:
            raise value_17
        def value_63():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_loader_src_resolve_ts_t2p_call_ve_8903f7b195(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_63()
            return _Function(fn_vendor_loader_src_resolve_ts_t2p_call_ve_8903f7b195, invoke, clone, state._function_code(fn_vendor_loader_src_resolve_ts_t2p_call_ve_8903f7b195), (state, ))
        value_64 = value_63()
        value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_resolve_ts:1400", "findScope", 1.0, "", True, True, value_64, True)
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_67 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_67 = value_67._value if not value_67._state else value_67.get()
        value_68 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_67, "default", "path", True)
        local_t2p_l38_1ba6fabe56_68 = value_68
        value_70 = local_t2p_l38_1ba6fabe56_68
        value_71 = "resolve"
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_70, value_72, True)
        local_t2p_l39_f5e4bdac94_73 = value_73
        value_75 = local_t2p_l38_1ba6fabe56_68
        value_76 = local_t2p_l39_f5e4bdac94_73
        value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_75, value_76, True)
        local_t2p_l40_8779ef86a9_77 = value_77
        value_79 = local_t2p_l40_8779ef86a9_77
        value_80 = local_t2p_l38_1ba6fabe56_68
        value_81 = local_t2p_l39_f5e4bdac94_73
        value_82 = local_t2p_l30_f4b3324412_5
        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
        value_84 = _Cell(value_83)
        value_85 = _Vector([value_84], 1)
        local_t2p_l41_2e65edf862_85 = _Cell(value_85)
        value_87 = local_t2p_l41_2e65edf862_85
        value_88 = value_87
        value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_79, value_80, value_81, value_88, True)
        value_90 = value_89
        value_91 = _Cell(value_90)
        value_92 = _Vector([value_91], 1)
        local_t2p_l42_cf6373f4d7_92 = _Cell(value_92)
        value_94 = local_t2p_l42_cf6373f4d7_92
        value_95 = value_94
        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_65, value_66, value_95, "findScope", True, True)
        raise _Return(value_96)
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_97)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_8903f7b195 = False
def fn_vendor_loader_src_resolve_ts_t2p_call_ve_8903f7b195(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_call_ve_8903f7b195"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
        local_t2p_l66_5e235f308e_3 = local_t2p_l66_5e235f308e_3._value if not local_t2p_l66_5e235f308e_3._state else local_t2p_l66_5e235f308e_3.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_8903f7b195, unit_51fda80c043a, unit_c6d0a8d45985
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_8903f7b195:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_f as unit_c6d0a8d45985
        _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_8903f7b195 = True
    try:
        value_5 = local_t2p_l64_adcd6ff785_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l66_5e235f308e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l63_db453540ac_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l66_5e235f308e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_findScope_1_25b68c5dd1(state, value_6, value_8, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f2cec23d7c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_f2cec23d7c(state, local_t2p_l136_ae846fa7aa_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_f2cec23d7c"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f2cec23d7c, unit_5301c8d9a58b, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f2cec23d7c:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_c as unit_5301c8d9a58b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f2cec23d7c = True
    try:
        value_2 = local_t2p_l136_ae846fa7aa_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l136_ae846fa7aa_0
            def value_6():
                def invoke(argument0):
                    return unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_570ad439ed(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_570ad439ed, invoke, clone, state._function_code(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_570ad439ed), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l136_ae846fa7aa_0
            def value_10():
                def invoke(argument0):
                    return unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_5ece0ae631(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_5ece0ae631, invoke, clone, state._function_code(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_1_5ece0ae631), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_fn_2074_ff74105a1c = False
def fn_vendor_loader_src_resolve_ts_t2p_fn_2074_ff74105a1c(state, local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1, local_t2p_l143_6d81c35155_2):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_fn_2074_ff74105a1c"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_fn_2074_ff74105a1c, unit_9cf40e83cb9a
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_fn_2074_ff74105a1c:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_vendor_loader_src_resolve_ts_t2p_fn_2074_ff74105a1c = True
    try:
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_292e2fae7b = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_292e2fae7b(state, local_t2p_l194_cfeac37c04_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_292e2fae7b"
    if not _by_value:
        local_t2p_l194_cfeac37c04_0 = local_t2p_l194_cfeac37c04_0._value if not local_t2p_l194_cfeac37c04_0._state else local_t2p_l194_cfeac37c04_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_292e2fae7b, unit_5301c8d9a58b, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_292e2fae7b:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_c as unit_5301c8d9a58b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_292e2fae7b = True
    try:
        value_2 = local_t2p_l194_cfeac37c04_0
        def value_3():
            def invoke(argument0):
                return unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_b1f7ecfbd4(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_b1f7ecfbd4, invoke, clone, state._function_code(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_b1f7ecfbd4), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_30d780fee1 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_30d780fee1(state, local_t2p_l200_41909c15b8_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_30d780fee1"
    if not _by_value:
        local_t2p_l200_41909c15b8_0 = local_t2p_l200_41909c15b8_0._value if not local_t2p_l200_41909c15b8_0._state else local_t2p_l200_41909c15b8_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_30d780fee1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_30d780fee1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_30d780fee1 = True
    try:
        value_2 = local_t2p_l200_41909c15b8_0
        value_3 = local_t2p_l200_41909c15b8_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:2904:2919:arrayPattern", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_2, value_4, True)
        value_6 = local_t2p_l200_41909c15b8_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b(state, local_t2p_l205_1523613f66_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b"
    if not _by_value:
        local_t2p_l205_1523613f66_0 = local_t2p_l205_1523613f66_0._value if not local_t2p_l205_1523613f66_0._state else local_t2p_l205_1523613f66_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b, unit_09df672743ae, unit_18fc1bd940ca, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b = True
    try:
        value_2 = local_t2p_l205_1523613f66_0
        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l206_5d7f623191_3 = value_3
        value_5 = local_t2p_l206_5d7f623191_3
        value_6 = "entries"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l207_f203ca8f52_8 = value_8
        value_10 = local_t2p_l206_5d7f623191_3
        value_11 = local_t2p_l207_f203ca8f52_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l208_22c452a454_12 = value_12
        value_14 = local_t2p_l208_22c452a454_12
        value_15 = local_t2p_l206_5d7f623191_3
        value_16 = local_t2p_l207_f203ca8f52_8
        value_17 = state.global_vendor_loader_src_resolve_ts_HELPER_FILE_e530b8246e
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_17, "HELPER_FILES", True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l209_724b6680cc_20 = _Cell(value_20)
        value_22 = local_t2p_l209_724b6680cc_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_23, True)
        value_25 = value_24
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_25, True)
        value_27 = local_t2p_l205_1523613f66_0
        def value_28():
            def invoke(argument0):
                return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6(state, _Cell(argument0))
            def clone():
                return value_28()
            return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6), (state, ))
        value_29 = value_28()
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_29, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7(state, local_t2p_l237_c486ecb3d7_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7"
    if not _by_value:
        local_t2p_l237_c486ecb3d7_0 = local_t2p_l237_c486ecb3d7_0._value if not local_t2p_l237_c486ecb3d7_0._state else local_t2p_l237_c486ecb3d7_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7, unit_18fc1bd940ca, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7dcb9486d749, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7 = True
    try:
        value_2 = local_t2p_l237_c486ecb3d7_0
        value_3 = state.global_vendor_loader_src_resolve_ts_cache_868___12981c984a
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3, "cache", True)
        local_t2p_l238_82cc8a8f4f_4 = value_4
        value_6 = local_t2p_l237_c486ecb3d7_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "scope_3643", True)
        local_t2p_l239_4a1fc9c484_7 = value_7
        value_9 = local_t2p_l238_82cc8a8f4f_4
        value_10 = local_t2p_l239_4a1fc9c484_7
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_10, True)
        local_t2p_l240_b2de68daa3_11 = value_11
        value_13 = local_t2p_l240_b2de68daa3_11
        value_14 = value_13.tag
        value_15 = value_14 == 0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l240_b2de68daa3_11
            value_18 = value_17.tag
            value_19 = value_18 == 1
            value_16 = value_19
        if value_16:
            def value_21():
                def invoke(argument0, argument1):
                    return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts__createReso_50e686a2cc(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_21()
                return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts__createReso_50e686a2cc, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts__createReso_50e686a2cc), (state, ))
            value_22 = value_21()
            value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2(state, "vendor_loader_src_resolve_ts:2724", "_createResolve", 1.0, value_22, True)
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = local_t2p_l237_c486ecb3d7_0
            value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_25, "scope_3643", True)
            value_27 = _Cell(value_26)
            value_28 = _Vector([value_27], 1)
            local_t2p_l241_ea025e53d8_28 = _Cell(value_28)
            value_30 = local_t2p_l241_ea025e53d8_28
            value_31 = value_30
            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_31, "_createResolve", True, True)
            local_t2p_l242_b6edf2537f_32 = value_32
            value_34 = local_t2p_l238_82cc8a8f4f_4
            value_35 = local_t2p_l239_4a1fc9c484_7
            value_36 = local_t2p_l242_b6edf2537f_32
            value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_34, value_35, value_36, True, True)
            value_38 = local_t2p_l242_b6edf2537f_32
            value_39 = value_38
            value_20 = value_39
        else:
            value_40 = local_t2p_l240_b2de68daa3_11
            value_20 = value_40
        value_41 = value_20
        value_42 = value_41
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_42, True)
        value_44 = local_t2p_l237_c486ecb3d7_0
        def value_45():
            def invoke(argument0):
                return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_3_154cdb718d(state, _Cell(argument0))
            def clone():
                return value_45()
            return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_3_154cdb718d, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_3_154cdb718d), (state, ))
        value_46 = value_45()
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_46, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_97483bc73a = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_97483bc73a(state, local_t2p_l253_976a7ba71d_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_97483bc73a"
    if not _by_value:
        local_t2p_l253_976a7ba71d_0 = local_t2p_l253_976a7ba71d_0._value if not local_t2p_l253_976a7ba71d_0._state else local_t2p_l253_976a7ba71d_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_97483bc73a, unit_a28d0c353178, unit_c6d0a8d45985
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_97483bc73a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_f as unit_c6d0a8d45985
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_97483bc73a = True
    try:
        value_2 = local_t2p_l253_976a7ba71d_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "scope_3643", "scope", False, True)
        value_4 = local_t2p_l253_976a7ba71d_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "resolve_3702", "resolve", False, True)
        value_6 = local_t2p_l253_976a7ba71d_0
        def value_7():
            def invoke(argument0):
                return unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_3_3acf0cd7c5(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_3_3acf0cd7c5, invoke, clone, state._function_code(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_3_3acf0cd7c5), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_cache_868___b581a5efe5 = False
def fn_vendor_loader_src_resolve_ts_cache_868___b581a5efe5(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_cache_868___b581a5efe5"
    global _linked_fn_vendor_loader_src_resolve_ts_cache_868___b581a5efe5, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_cache_868___b581a5efe5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_cache_868___b581a5efe5 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cache", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
