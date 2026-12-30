# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53"
    if not _by_value:
        local_t2p_l66_5e235f308e_3 = local_t2p_l66_5e235f308e_3._value if not local_t2p_l66_5e235f308e_3._state else local_t2p_l66_5e235f308e_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53, unit_014911dcc996, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a3f5c78ce292, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292", "isDraft", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l66_5e235f308e_3
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l67_c324e1f797_11 = _Cell(value_11)
        value_13 = local_t2p_l67_c324e1f797_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "isDraft", True, True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        value_17 = not (value_16)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            def value_21():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_21()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_22 = value_21()
            value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_22, True)
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = 15.0
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l66_5e235f308e_3
            value_29 = _Cell(value_28)
            value_30 = _Vector([value_27, value_29], 2)
            local_t2p_l68_7c1e8a52bd_30 = _Cell(value_30)
            value_32 = local_t2p_l68_7c1e8a52bd_30
            value_33 = value_32
            value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_33, "die", True, True)
        else:
            pass
        value_35 = local_t2p_l66_5e235f308e_3
        value_36 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_36, "DRAFT_STATE", True)
        value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_35, value_37, True)
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "base_", True)
        return value_39
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_40
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514(state, local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3, local_t2p_l754_13cbea76dc_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514"
    if not _by_value:
        local_t2p_l754_13cbea76dc_4 = local_t2p_l754_13cbea76dc_4._value if not local_t2p_l754_13cbea76dc_4._state else local_t2p_l754_13cbea76dc_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514 = True
    try:
        value_6 = "Cannot use a proxy that has been revoked. Did you pass an object from inside an immer function to an async process? "
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l754_13cbea76dc_4
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_8, True)
        return value_9
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, local_t2p_l781_c47e86511d_0, local_t2p_l782_9fb05ece17_1, local_t2p_l783_2669cbf378_2, local_t2p_l784_c1f4f6aa18_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293"
    if not _by_value:
        local_t2p_l781_c47e86511d_0 = local_t2p_l781_c47e86511d_0._value if not local_t2p_l781_c47e86511d_0._state else local_t2p_l781_c47e86511d_0.get()
        local_t2p_l782_9fb05ece17_1 = local_t2p_l782_9fb05ece17_1._value if not local_t2p_l782_9fb05ece17_1._state else local_t2p_l782_9fb05ece17_1.get()
        local_t2p_l784_c1f4f6aa18_3 = local_t2p_l784_c1f4f6aa18_3._value if not local_t2p_l784_c1f4f6aa18_3._state else local_t2p_l784_c1f4f6aa18_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, unit_51fda80c043a, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293 = True
    try:
        value_5 = local_t2p_l782_9fb05ece17_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l784_c1f4f6aa18_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l781_c47e86511d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l784_c1f4f6aa18_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8(state, local_t2p_l828_23cbb029ff_0, local_t2p_l829_99e41982d7_1, local_t2p_l830_503ec3ddf1_2, local_t2p_l831_ccd751c3fb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8"
    if not _by_value:
        local_t2p_l828_23cbb029ff_0 = local_t2p_l828_23cbb029ff_0._value if not local_t2p_l828_23cbb029ff_0._state else local_t2p_l828_23cbb029ff_0.get()
        local_t2p_l829_99e41982d7_1 = local_t2p_l829_99e41982d7_1._value if not local_t2p_l829_99e41982d7_1._state else local_t2p_l829_99e41982d7_1.get()
        local_t2p_l831_ccd751c3fb_3 = local_t2p_l831_ccd751c3fb_3._value if not local_t2p_l831_ccd751c3fb_3._state else local_t2p_l831_ccd751c3fb_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8, unit_51fda80c043a, unit_92e2750ee2ae
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8 = True
    try:
        value_5 = local_t2p_l829_99e41982d7_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l831_ccd751c3fb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l828_23cbb029ff_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l831_ccd751c3fb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_8e35c149e5(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80(state, local_t2p_l840_306f836722_0, local_t2p_l841_64d3f155f0_1, local_t2p_l842_6642327029_2, local_t2p_l843_fa5e63dcb0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80"
    if not _by_value:
        local_t2p_l843_fa5e63dcb0_3 = local_t2p_l843_fa5e63dcb0_3._value if not local_t2p_l843_fa5e63dcb0_3._state else local_t2p_l843_fa5e63dcb0_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:5906", "freeze", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l843_fa5e63dcb0_3
        value_10 = _Cell(value_9)
        value_11 = True
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_10, value_13], 2)
        local_t2p_l844_629c53ca5e_14 = _Cell(value_14)
        value_16 = local_t2p_l844_629c53ca5e_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_17, "freeze", True, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32(state, local_t2p_l861_4b34706d3a_0, local_t2p_l862_a313879781_1, local_t2p_l863_185c50f04b_2, local_t2p_l864_9b48ecaf9c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32"
    if not _by_value:
        local_t2p_l861_4b34706d3a_0 = local_t2p_l861_4b34706d3a_0._value if not local_t2p_l861_4b34706d3a_0._state else local_t2p_l861_4b34706d3a_0.get()
        local_t2p_l862_a313879781_1 = local_t2p_l862_a313879781_1._value if not local_t2p_l862_a313879781_1._state else local_t2p_l862_a313879781_1.get()
        local_t2p_l864_9b48ecaf9c_3 = local_t2p_l864_9b48ecaf9c_3._value if not local_t2p_l864_9b48ecaf9c_3._state else local_t2p_l864_9b48ecaf9c_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32 = True
    try:
        value_5 = local_t2p_l862_a313879781_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l864_9b48ecaf9c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l861_4b34706d3a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l864_9b48ecaf9c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_f8a5f3f332(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf(state, local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1, local_t2p_l1348_742556e8e3_2, local_t2p_l1349_ff749b0420_3, local_t2p_l1350_ddfdc68450_4, local_t2p_l1351_23c3010850_5, local_t2p_l1352_e7558644dc_6, local_t2p_l1353_bd557e7b70_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf"
    if not _by_value:
        local_t2p_l1346_ad29a86e6d_0 = local_t2p_l1346_ad29a86e6d_0._value if not local_t2p_l1346_ad29a86e6d_0._state else local_t2p_l1346_ad29a86e6d_0.get()
        local_t2p_l1347_9a48aa4f2f_1 = local_t2p_l1347_9a48aa4f2f_1._value if not local_t2p_l1347_9a48aa4f2f_1._state else local_t2p_l1347_9a48aa4f2f_1.get()
        local_t2p_l1348_742556e8e3_2 = local_t2p_l1348_742556e8e3_2._value if not local_t2p_l1348_742556e8e3_2._state else local_t2p_l1348_742556e8e3_2.get()
        local_t2p_l1349_ff749b0420_3 = local_t2p_l1349_ff749b0420_3._value if not local_t2p_l1349_ff749b0420_3._state else local_t2p_l1349_ff749b0420_3.get()
        local_t2p_l1350_ddfdc68450_4 = local_t2p_l1350_ddfdc68450_4._value if not local_t2p_l1350_ddfdc68450_4._state else local_t2p_l1350_ddfdc68450_4.get()
        local_t2p_l1351_23c3010850_5 = local_t2p_l1351_23c3010850_5._value if not local_t2p_l1351_23c3010850_5._state else local_t2p_l1351_23c3010850_5.get()
        local_t2p_l1353_bd557e7b70_7 = local_t2p_l1353_bd557e7b70_7._value if not local_t2p_l1353_bd557e7b70_7._state else local_t2p_l1353_bd557e7b70_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf = True
    try:
        value_9 = local_t2p_l1346_ad29a86e6d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1347_9a48aa4f2f_1
        value_12 = local_t2p_l1348_742556e8e3_2
        value_13 = local_t2p_l1349_ff749b0420_3
        value_14 = local_t2p_l1353_bd557e7b70_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1350_ddfdc68450_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1351_23c3010850_5
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1353_bd557e7b70_7
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 0.0, True)
        value_22 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_2cdb11f3a0(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991(state, local_t2p_l1431_9c67c33386_0, local_t2p_l1432_f66f0d12da_1, local_t2p_l1433_0edc1c16a8_2, local_t2p_l1434_1598aff987_3, local_t2p_l1435_bc94475ec9_4, local_t2p_l1436_130cf73c22_5, local_t2p_l1437_9a268fad33_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991"
    if not _by_value:
        local_t2p_l1432_f66f0d12da_1 = local_t2p_l1432_f66f0d12da_1._value if not local_t2p_l1432_f66f0d12da_1._state else local_t2p_l1432_f66f0d12da_1.get()
        local_t2p_l1433_0edc1c16a8_2 = local_t2p_l1433_0edc1c16a8_2._value if not local_t2p_l1433_0edc1c16a8_2._state else local_t2p_l1433_0edc1c16a8_2.get()
        local_t2p_l1437_9a268fad33_6 = local_t2p_l1437_9a268fad33_6._value if not local_t2p_l1437_9a268fad33_6._state else local_t2p_l1437_9a268fad33_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991 = True
    try:
        value_8 = local_t2p_l1432_f66f0d12da_1
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _Vector([], 0)
        local_t2p_l1438_abc0c0ef06_10 = _Cell(value_10)
        value_12 = local_t2p_l1438_abc0c0ef06_10._value if not local_t2p_l1438_abc0c0ef06_10._state else local_t2p_l1438_abc0c0ef06_10.get()
        value_13 = local_t2p_l1437_9a268fad33_6
        value_14 = value_12.capacity
        try:
            value_12.cells.append(_Cell(value_13))
            value_15 = len(value_12.cells)
            value_12.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
            if value_12.capacity != value_14:
                value_12.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_16 = local_t2p_l1438_abc0c0ef06_10
        value_17 = local_t2p_l1433_0edc1c16a8_2
        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_16, value_17, True)
        value_19 = local_t2p_l1438_abc0c0ef06_10
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_20, "base", True, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b(state, local_t2p_l1503_c15165fe78_0, local_t2p_l1504_5bcf5dec1c_1, local_t2p_l1505_d5ef840ef8_2, local_t2p_l1506_64be332e84_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b"
    if not _by_value:
        local_t2p_l1503_c15165fe78_0 = local_t2p_l1503_c15165fe78_0._value if not local_t2p_l1503_c15165fe78_0._state else local_t2p_l1503_c15165fe78_0.get()
        local_t2p_l1504_5bcf5dec1c_1 = local_t2p_l1504_5bcf5dec1c_1._value if not local_t2p_l1504_5bcf5dec1c_1._state else local_t2p_l1504_5bcf5dec1c_1.get()
        local_t2p_l1505_d5ef840ef8_2 = local_t2p_l1505_d5ef840ef8_2._value if not local_t2p_l1505_d5ef840ef8_2._state else local_t2p_l1505_d5ef840ef8_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9efdf695ef3d, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b = True
    try:
        value_5 = local_t2p_l1504_5bcf5dec1c_1
        local_t2p_l1507_9728d5a870_5 = value_5
        value_7 = "autoFreeze_"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        local_t2p_l1508_b6b480bde9_8 = value_8
        value_10 = True
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        local_t2p_l1509_b53483743d_11 = value_11
        value_13 = local_t2p_l1507_9728d5a870_5
        value_14 = local_t2p_l1508_b6b480bde9_8
        value_15 = local_t2p_l1509_b53483743d_11
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_13, value_14, value_15, True, True)
        value_17 = local_t2p_l1509_b53483743d_11
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l1504_5bcf5dec1c_1
        local_t2p_l1510_6138a3bfe8_20 = value_20
        value_22 = "useStrictShallowCopy_"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        local_t2p_l1511_ccf4a2c3c8_23 = value_23
        value_25 = False
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        local_t2p_l1512_9bdb08a4b7_26 = value_26
        value_28 = local_t2p_l1510_6138a3bfe8_20
        value_29 = local_t2p_l1511_ccf4a2c3c8_23
        value_30 = local_t2p_l1512_9bdb08a4b7_26
        value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_28, value_29, value_30, True, True)
        value_32 = local_t2p_l1512_9bdb08a4b7_26
        value_33 = value_32
        value_34 = value_33
        value_35 = local_t2p_l1504_5bcf5dec1c_1
        local_t2p_l1513_dfad8940a9_35 = value_35
        value_37 = "useStrictIteration_"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        local_t2p_l1514_fb6db232c5_38 = value_38
        value_40 = True
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
        local_t2p_l1515_03dadc0f6a_41 = value_41
        value_43 = local_t2p_l1513_dfad8940a9_35
        value_44 = local_t2p_l1514_fb6db232c5_38
        value_45 = local_t2p_l1515_03dadc0f6a_41
        value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_43, value_44, value_45, True, True)
        value_47 = local_t2p_l1515_03dadc0f6a_41
        value_48 = value_47
        value_49 = value_48
        value_50 = local_t2p_l1504_5bcf5dec1c_1
        local_t2p_l1516_06f61a9aa2_50 = value_50
        value_52 = "produce"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        local_t2p_l1517_e1e7112b94_53 = value_53
        value_55 = local_t2p_l1503_c15165fe78_0
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l1504_5bcf5dec1c_1
        value_58 = _Cell(value_57)
        def value_59(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_60 = capture0._value if not capture0._state else capture0.get()
                value_61 = _Cell(value_60)
                value_62 = capture1._value if not capture1._state else capture1.get()
                value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                value_64 = _Cell(value_63)
                return value_59(value_61, value_64)
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0), (state, capture0, capture1,))
        value_65 = value_59(value_56, value_58)
        value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", False, True, value_65, True)
        local_t2p_l1518_a18278d261_66 = value_66
        value_68 = local_t2p_l1516_06f61a9aa2_50
        value_69 = local_t2p_l1517_e1e7112b94_53
        value_70 = local_t2p_l1518_a18278d261_66
        value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_68, value_69, value_70, True, True)
        value_72 = local_t2p_l1518_a18278d261_66
        value_73 = value_72
        value_74 = value_73
        value_75 = local_t2p_l1504_5bcf5dec1c_1
        local_t2p_l1519_3a6d5b8c39_75 = value_75
        value_77 = "produceWithPatches"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        local_t2p_l1520_c39725d8eb_78 = value_78
        value_80 = local_t2p_l1503_c15165fe78_0
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l1504_5bcf5dec1c_1
        value_83 = _Cell(value_82)
        def value_84(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _Cell(value_85)
                value_87 = capture1._value if not capture1._state else capture1.get()
                value_88 = _storage._copy_e18b50ad06c684(value_87, True)
                value_89 = _Cell(value_88)
                return value_84(value_86, value_89)
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0), (state, capture0, capture1,))
        value_90 = value_84(value_81, value_83)
        value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_90, True)
        local_t2p_l1521_01997123cb_91 = value_91
        value_93 = local_t2p_l1519_3a6d5b8c39_75
        value_94 = local_t2p_l1520_c39725d8eb_78
        value_95 = local_t2p_l1521_01997123cb_91
        value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_93, value_94, value_95, True, True)
        value_97 = local_t2p_l1521_01997123cb_91
        value_98 = value_97
        value_99 = value_98
        value_100 = local_t2p_l1505_d5ef840ef8_2
        local_t2p_l1522_212f692a1a_100 = value_100
        value_102 = local_t2p_l1522_212f692a1a_100
        value_103 = value_102.tag
        value_104 = value_103 == 0
        value_105 = value_104
        if not value_104:
            value_106 = local_t2p_l1522_212f692a1a_100
            value_107 = value_106.tag
            value_108 = value_107 == 1
            value_105 = value_108
        if value_105:
            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_109 = value_110
        else:
            value_111 = local_t2p_l1522_212f692a1a_100
            value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_111, "autoFreeze", True)
            value_109 = value_112
        value_113 = value_109
        value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_113, True)
        value_115 = value_114
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
        value_117 = "boolean"
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
        value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_116, value_118, True)
        value_120 = value_119
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_120,))
        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_121, True)
        if value_122:
            value_123 = local_t2p_l1504_5bcf5dec1c_1
            local_t2p_l1523_60ece38d42_123 = value_123
            value_125 = local_t2p_l1523_60ece38d42_123
            value_126 = "setAutoFreeze"
            value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
            value_128 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_125, value_127, True)
            local_t2p_l1524_0d5aecad37_128 = value_128
            value_130 = local_t2p_l1523_60ece38d42_123
            value_131 = local_t2p_l1524_0d5aecad37_128
            value_132 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_130, value_131, True)
            local_t2p_l1525_6ce5f32d6a_132 = value_132
            value_134 = local_t2p_l1525_6ce5f32d6a_132
            value_135 = local_t2p_l1523_60ece38d42_123
            value_136 = local_t2p_l1524_0d5aecad37_128
            value_137 = local_t2p_l1505_d5ef840ef8_2
            value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "autoFreeze", True)
            value_139 = _Cell(value_138)
            value_140 = _Vector([value_139], 1)
            local_t2p_l1526_ae5860fdbb_140 = _Cell(value_140)
            value_142 = local_t2p_l1526_ae5860fdbb_140
            value_143 = value_142
            value_144 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_134, value_135, value_136, value_143, True)
            value_145 = value_144
        else:
            pass
        value_146 = local_t2p_l1505_d5ef840ef8_2
        local_t2p_l1527_b5c3df7bb0_146 = value_146
        value_148 = local_t2p_l1527_b5c3df7bb0_146
        value_149 = value_148.tag
        value_150 = value_149 == 0
        value_151 = value_150
        if not value_150:
            value_152 = local_t2p_l1527_b5c3df7bb0_146
            value_153 = value_152.tag
            value_154 = value_153 == 1
            value_151 = value_154
        if value_151:
            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_155 = value_156
        else:
            value_157 = local_t2p_l1527_b5c3df7bb0_146
            value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_157, "useStrictShallowCopy", True)
            value_155 = value_158
        value_159 = value_155
        value_160 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_159, True)
        value_161 = value_160
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
        value_163 = "boolean"
        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
        value_165 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_162, value_164, True)
        value_166 = value_165
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_166,))
        value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_167, True)
        if value_168:
            value_169 = local_t2p_l1504_5bcf5dec1c_1
            local_t2p_l1528_573427bb05_169 = value_169
            value_171 = local_t2p_l1528_573427bb05_169
            value_172 = "setUseStrictShallowCopy"
            value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
            value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_171, value_173, True)
            local_t2p_l1529_2cdfe32e2a_174 = value_174
            value_176 = local_t2p_l1528_573427bb05_169
            value_177 = local_t2p_l1529_2cdfe32e2a_174
            value_178 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_176, value_177, True)
            local_t2p_l1530_bff00b1b89_178 = value_178
            value_180 = local_t2p_l1530_bff00b1b89_178
            value_181 = local_t2p_l1528_573427bb05_169
            value_182 = local_t2p_l1529_2cdfe32e2a_174
            value_183 = local_t2p_l1505_d5ef840ef8_2
            value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_183, "useStrictShallowCopy", True)
            value_185 = _Cell(value_184)
            value_186 = _Vector([value_185], 1)
            local_t2p_l1531_b5bcb4915c_186 = _Cell(value_186)
            value_188 = local_t2p_l1531_b5bcb4915c_186
            value_189 = value_188
            value_190 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_180, value_181, value_182, value_189, True)
            value_191 = value_190
        else:
            pass
        value_192 = local_t2p_l1505_d5ef840ef8_2
        local_t2p_l1532_3de3f6f628_192 = value_192
        value_194 = local_t2p_l1532_3de3f6f628_192
        value_195 = value_194.tag
        value_196 = value_195 == 0
        value_197 = value_196
        if not value_196:
            value_198 = local_t2p_l1532_3de3f6f628_192
            value_199 = value_198.tag
            value_200 = value_199 == 1
            value_197 = value_200
        if value_197:
            value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_201 = value_202
        else:
            value_203 = local_t2p_l1532_3de3f6f628_192
            value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_203, "useStrictIteration", True)
            value_201 = value_204
        value_205 = value_201
        value_206 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_205, True)
        value_207 = value_206
        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
        value_209 = "boolean"
        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
        value_211 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_208, value_210, True)
        value_212 = value_211
        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_212,))
        value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_213, True)
        if value_214:
            value_215 = local_t2p_l1504_5bcf5dec1c_1
            local_t2p_l1533_4e7cc570f9_215 = value_215
            value_217 = local_t2p_l1533_4e7cc570f9_215
            value_218 = "setUseStrictIteration"
            value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
            value_220 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_217, value_219, True)
            local_t2p_l1534_2f0126af09_220 = value_220
            value_222 = local_t2p_l1533_4e7cc570f9_215
            value_223 = local_t2p_l1534_2f0126af09_220
            value_224 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_222, value_223, True)
            local_t2p_l1535_5856fc5108_224 = value_224
            value_226 = local_t2p_l1535_5856fc5108_224
            value_227 = local_t2p_l1533_4e7cc570f9_215
            value_228 = local_t2p_l1534_2f0126af09_220
            value_229 = local_t2p_l1505_d5ef840ef8_2
            value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_229, "useStrictIteration", True)
            value_231 = _Cell(value_230)
            value_232 = _Vector([value_231], 1)
            local_t2p_l1536_d8bb7059b9_232 = _Cell(value_232)
            value_234 = local_t2p_l1536_d8bb7059b9_232
            value_235 = value_234
            value_236 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_226, value_227, value_228, value_235, True)
            value_237 = value_236
        else:
            pass
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_238
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0(state, local_t2p_l1583_a645ce4491_0, local_t2p_l1584_dc044e874b_1, local_t2p_l1585_321631bf4c_2, local_t2p_l1586_768e866e13_3, local_t2p_l1587_003c71ccc2_4, local_t2p_l1588_00f54d98b5_5, local_t2p_l1589_cb5f17c588_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0"
    if not _by_value:
        local_t2p_l1583_a645ce4491_0 = local_t2p_l1583_a645ce4491_0._value if not local_t2p_l1583_a645ce4491_0._state else local_t2p_l1583_a645ce4491_0.get()
        local_t2p_l1584_dc044e874b_1 = local_t2p_l1584_dc044e874b_1._value if not local_t2p_l1584_dc044e874b_1._state else local_t2p_l1584_dc044e874b_1.get()
        local_t2p_l1585_321631bf4c_2 = local_t2p_l1585_321631bf4c_2._value if not local_t2p_l1585_321631bf4c_2._state else local_t2p_l1585_321631bf4c_2.get()
        local_t2p_l1586_768e866e13_3 = local_t2p_l1586_768e866e13_3._value if not local_t2p_l1586_768e866e13_3._state else local_t2p_l1586_768e866e13_3.get()
        local_t2p_l1587_003c71ccc2_4 = local_t2p_l1587_003c71ccc2_4._value if not local_t2p_l1587_003c71ccc2_4._state else local_t2p_l1587_003c71ccc2_4.get()
        local_t2p_l1588_00f54d98b5_5 = local_t2p_l1588_00f54d98b5_5._value if not local_t2p_l1588_00f54d98b5_5._state else local_t2p_l1588_00f54d98b5_5.get()
        local_t2p_l1589_cb5f17c588_6 = local_t2p_l1589_cb5f17c588_6._value if not local_t2p_l1589_cb5f17c588_6._state else local_t2p_l1589_cb5f17c588_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0, unit_51fda80c043a, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0 = True
    try:
        value_8 = local_t2p_l1583_a645ce4491_0
        value_9 = local_t2p_l1584_dc044e874b_1
        value_10 = local_t2p_l1585_321631bf4c_2
        value_11 = local_t2p_l1589_cb5f17c588_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1586_768e866e13_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1587_003c71ccc2_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1588_00f54d98b5_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l1589_cb5f17c588_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l1589_cb5f17c588_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = local_t2p_l1589_cb5f17c588_6
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 2.0, True)
        value_25 = local_t2p_l1589_cb5f17c588_6
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 3.0, True)
        value_27 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f(state, local_t2p_l2021_6c11494aa6_0, local_t2p_l2022_abd7266ad3_1, local_t2p_l2023_216a383f8e_2, local_t2p_l2024_1b5c157ef9_3, local_t2p_l2025_8c86e5e9eb_4, local_t2p_l2026_c3ce8ca4e1_5, local_t2p_l2027_7b6740b37e_6, local_t2p_l2028_c3e23506d4_7, local_t2p_l2029_00806345f5_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f"
    if not _by_value:
        local_t2p_l2021_6c11494aa6_0 = local_t2p_l2021_6c11494aa6_0._value if not local_t2p_l2021_6c11494aa6_0._state else local_t2p_l2021_6c11494aa6_0.get()
        local_t2p_l2022_abd7266ad3_1 = local_t2p_l2022_abd7266ad3_1._value if not local_t2p_l2022_abd7266ad3_1._state else local_t2p_l2022_abd7266ad3_1.get()
        local_t2p_l2023_216a383f8e_2 = local_t2p_l2023_216a383f8e_2._value if not local_t2p_l2023_216a383f8e_2._state else local_t2p_l2023_216a383f8e_2.get()
        local_t2p_l2024_1b5c157ef9_3 = local_t2p_l2024_1b5c157ef9_3._value if not local_t2p_l2024_1b5c157ef9_3._state else local_t2p_l2024_1b5c157ef9_3.get()
        local_t2p_l2025_8c86e5e9eb_4 = local_t2p_l2025_8c86e5e9eb_4._value if not local_t2p_l2025_8c86e5e9eb_4._state else local_t2p_l2025_8c86e5e9eb_4.get()
        local_t2p_l2026_c3ce8ca4e1_5 = local_t2p_l2026_c3ce8ca4e1_5._value if not local_t2p_l2026_c3ce8ca4e1_5._state else local_t2p_l2026_c3ce8ca4e1_5.get()
        local_t2p_l2027_7b6740b37e_6 = local_t2p_l2027_7b6740b37e_6._value if not local_t2p_l2027_7b6740b37e_6._state else local_t2p_l2027_7b6740b37e_6.get()
        local_t2p_l2028_c3e23506d4_7 = local_t2p_l2028_c3e23506d4_7._value if not local_t2p_l2028_c3e23506d4_7._state else local_t2p_l2028_c3e23506d4_7.get()
        local_t2p_l2029_00806345f5_8 = local_t2p_l2029_00806345f5_8._value if not local_t2p_l2029_00806345f5_8._state else local_t2p_l2029_00806345f5_8.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f, unit_29c5323b51b8, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f = True
    try:
        value_10 = local_t2p_l2021_6c11494aa6_0
        value_11 = local_t2p_l2022_abd7266ad3_1
        value_12 = local_t2p_l2023_216a383f8e_2
        value_13 = local_t2p_l2024_1b5c157ef9_3
        value_14 = local_t2p_l2025_8c86e5e9eb_4
        value_15 = local_t2p_l2029_00806345f5_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l2026_c3ce8ca4e1_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l2027_7b6740b37e_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l2028_c3e23506d4_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l2029_00806345f5_8
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = local_t2p_l2029_00806345f5_8
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 1.0, True)
        value_27 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, value_22, value_24, value_26, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759(state, local_t2p_l2053_417bc2a860_0, local_t2p_l2054_6957ba8b43_1, local_t2p_l2055_903339b70d_2, local_t2p_l2056_5152425bb9_3, local_t2p_l2057_144e9cf091_4, local_t2p_l2058_19d22b17ee_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759"
    if not _by_value:
        local_t2p_l2053_417bc2a860_0 = local_t2p_l2053_417bc2a860_0._value if not local_t2p_l2053_417bc2a860_0._state else local_t2p_l2053_417bc2a860_0.get()
        local_t2p_l2058_19d22b17ee_5 = local_t2p_l2058_19d22b17ee_5._value if not local_t2p_l2058_19d22b17ee_5._state else local_t2p_l2058_19d22b17ee_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759, unit_014911dcc996, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_e2be5241c219, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cloned", False, True)
        local_t2p_l2059_8a28fed5bd_7 = value_7
        def value_9():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_9()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
        value_10 = value_9()
        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l2058_19d22b17ee_5
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l2060_27627d0809_15 = _Cell(value_15)
        value_17 = local_t2p_l2060_27627d0809_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "isDraftable", True, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        value_21 = not (value_20)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_25 = local_t2p_l2058_19d22b17ee_5
            return value_25
        else:
            pass
        value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l2061_8bd6a5e5f5_26 = value_26
        value_28 = local_t2p_l2061_8bd6a5e5f5_26
        value_29 = "isArray"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l2062_97c7cb64ef_31 = value_31
        value_33 = local_t2p_l2061_8bd6a5e5f5_26
        value_34 = local_t2p_l2062_97c7cb64ef_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l2063_eb7db15486_35 = value_35
        value_37 = local_t2p_l2063_eb7db15486_35
        value_38 = local_t2p_l2061_8bd6a5e5f5_26
        value_39 = local_t2p_l2062_97c7cb64ef_31
        value_40 = local_t2p_l2058_19d22b17ee_5
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_41], 1)
        local_t2p_l2064_4787004fb5_42 = _Cell(value_42)
        value_44 = local_t2p_l2064_4787004fb5_42
        value_45 = value_44
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_45, True)
        value_47 = value_46
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = local_t2p_l2058_19d22b17ee_5
            local_t2p_l2065_f818bd569b_49 = value_49
            value_51 = local_t2p_l2065_f818bd569b_49
            value_52 = "map"
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
            value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
            local_t2p_l2066_d5a66c5a64_54 = value_54
            value_56 = local_t2p_l2065_f818bd569b_49
            value_57 = local_t2p_l2066_d5a66c5a64_54
            value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
            local_t2p_l2067_d8eca857ac_58 = value_58
            value_60 = local_t2p_l2067_d8eca857ac_58
            value_61 = local_t2p_l2065_f818bd569b_49
            value_62 = local_t2p_l2066_d5a66c5a64_54
            value_63 = local_t2p_l2053_417bc2a860_0
            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
            value_65 = _Cell(value_64)
            value_66 = _Vector([value_65], 1)
            local_t2p_l2068_5377bab668_66 = _Cell(value_66)
            value_68 = local_t2p_l2068_5377bab668_66
            value_69 = value_68
            value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_69, True)
            value_71 = value_70
            return value_71
        else:
            pass
        def value_72():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_72()
            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293), (state, ))
        value_73 = value_72()
        value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4529", "isMap", 1.0, "", True, True, value_73, True)
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_76 = local_t2p_l2058_19d22b17ee_5
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_77], 1)
        local_t2p_l2069_8a3b829e20_78 = _Cell(value_78)
        value_80 = local_t2p_l2069_8a3b829e20_78
        value_81 = value_80
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_75, value_81, "isMap", True, True)
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
        if value_83:
            value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
            value_85 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
            local_t2p_l2070_dfad6d69bb_85 = value_85
            value_87 = local_t2p_l2070_dfad6d69bb_85
            value_88 = "from"
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
            value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_87, value_89, True)
            local_t2p_l2071_b6da5a1728_90 = value_90
            value_92 = local_t2p_l2070_dfad6d69bb_85
            value_93 = local_t2p_l2071_b6da5a1728_90
            value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_92, value_93, True)
            local_t2p_l2072_1a51a01082_94 = value_94
            value_96 = local_t2p_l2072_1a51a01082_94
            value_97 = local_t2p_l2070_dfad6d69bb_85
            value_98 = local_t2p_l2071_b6da5a1728_90
            value_99 = local_t2p_l2058_19d22b17ee_5
            local_t2p_l2073_d9ae32f1cd_99 = value_99
            value_101 = local_t2p_l2073_d9ae32f1cd_99
            value_102 = "entries"
            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
            value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_101, value_103, True)
            local_t2p_l2074_aa09c032c7_104 = value_104
            value_106 = local_t2p_l2073_d9ae32f1cd_99
            value_107 = local_t2p_l2074_aa09c032c7_104
            value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_106, value_107, True)
            local_t2p_l2075_a1551d4a7a_108 = value_108
            value_110 = local_t2p_l2075_a1551d4a7a_108
            value_111 = local_t2p_l2073_d9ae32f1cd_99
            value_112 = local_t2p_l2074_aa09c032c7_104
            value_113 = _Vector([], 0)
            local_t2p_l2076_9111a9729a_113 = _Cell(value_113)
            value_115 = local_t2p_l2076_9111a9729a_113
            value_116 = value_115
            value_117 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_110, value_111, value_112, value_116, True)
            value_118 = value_117
            value_119 = _Cell(value_118)
            value_120 = _Vector([value_119], 1)
            local_t2p_l2077_098d73c45b_120 = _Cell(value_120)
            value_122 = local_t2p_l2077_098d73c45b_120
            value_123 = value_122
            value_124 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_96, value_97, value_98, value_123, True)
            value_125 = value_124
            local_t2p_l2078_8b5896a18e_125 = value_125
            value_127 = local_t2p_l2078_8b5896a18e_125
            value_128 = "map"
            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
            value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_127, value_129, True)
            local_t2p_l2079_8512047026_130 = value_130
            value_132 = local_t2p_l2078_8b5896a18e_125
            value_133 = local_t2p_l2079_8512047026_130
            value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_132, value_133, True)
            local_t2p_l2080_34b6c3a29c_134 = value_134
            value_136 = local_t2p_l2080_34b6c3a29c_134
            value_137 = local_t2p_l2078_8b5896a18e_125
            value_138 = local_t2p_l2079_8512047026_130
            value_139 = local_t2p_l2053_417bc2a860_0
            value_140 = _Cell(value_139)
            def value_141(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_142 = capture0._value if not capture0._state else capture0.get()
                    value_143 = _Cell(value_142)
                    return value_141(value_143)
                return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383), (state, capture0,))
            value_144 = value_141(value_140)
            value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_144, True)
            value_146 = _Cell(value_145)
            value_147 = _Vector([value_146], 1)
            local_t2p_l2081_91e746e817_147 = _Cell(value_147)
            value_149 = local_t2p_l2081_91e746e817_147
            value_150 = value_149
            value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_136, value_137, value_138, value_150, True)
            value_152 = value_151
            value_153 = _Cell(value_152)
            value_154 = _Vector([value_153], 1)
            local_t2p_l2082_b133ec412f_154 = _Cell(value_154)
            value_156 = local_t2p_l2082_b133ec412f_154
            value_157 = value_156
            value_158 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_84, value_157, True)
            return value_158
        else:
            pass
        def value_159():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_159()
            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc), (state, ))
        value_160 = value_159()
        value_161 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4588", "isSet", 1.0, "", True, True, value_160, True)
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_163 = local_t2p_l2058_19d22b17ee_5
        value_164 = _Cell(value_163)
        value_165 = _Vector([value_164], 1)
        local_t2p_l2083_eb28528119_165 = _Cell(value_165)
        value_167 = local_t2p_l2083_eb28528119_165
        value_168 = value_167
        value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_161, value_162, value_168, "isSet", True, True)
        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_169, True)
        if value_170:
            value_171 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_172 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
            local_t2p_l2084_d8c24e59da_172 = value_172
            value_174 = local_t2p_l2084_d8c24e59da_172
            value_175 = "from"
            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
            value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_174, value_176, True)
            local_t2p_l2085_1636a98ccb_177 = value_177
            value_179 = local_t2p_l2084_d8c24e59da_172
            value_180 = local_t2p_l2085_1636a98ccb_177
            value_181 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_179, value_180, True)
            local_t2p_l2086_1afdb1e639_181 = value_181
            value_183 = local_t2p_l2086_1afdb1e639_181
            value_184 = local_t2p_l2084_d8c24e59da_172
            value_185 = local_t2p_l2085_1636a98ccb_177
            value_186 = local_t2p_l2058_19d22b17ee_5
            value_187 = _Cell(value_186)
            value_188 = _Vector([value_187], 1)
            local_t2p_l2087_7ab6240dc0_188 = _Cell(value_188)
            value_190 = local_t2p_l2087_7ab6240dc0_188
            value_191 = value_190
            value_192 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_183, value_184, value_185, value_191, True)
            value_193 = value_192
            local_t2p_l2088_c9c74dd12a_193 = value_193
            value_195 = local_t2p_l2088_c9c74dd12a_193
            value_196 = "map"
            value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
            value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_195, value_197, True)
            local_t2p_l2089_45b0b1a2e8_198 = value_198
            value_200 = local_t2p_l2088_c9c74dd12a_193
            value_201 = local_t2p_l2089_45b0b1a2e8_198
            value_202 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_200, value_201, True)
            local_t2p_l2090_40d09093cb_202 = value_202
            value_204 = local_t2p_l2090_40d09093cb_202
            value_205 = local_t2p_l2088_c9c74dd12a_193
            value_206 = local_t2p_l2089_45b0b1a2e8_198
            value_207 = local_t2p_l2053_417bc2a860_0
            value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207, True)
            value_209 = _Cell(value_208)
            value_210 = _Vector([value_209], 1)
            local_t2p_l2091_43a546c83e_210 = _Cell(value_210)
            value_212 = local_t2p_l2091_43a546c83e_210
            value_213 = value_212
            value_214 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_204, value_205, value_206, value_213, True)
            value_215 = value_214
            value_216 = _Cell(value_215)
            value_217 = _Vector([value_216], 1)
            local_t2p_l2092_76ee652a21_217 = _Cell(value_217)
            value_219 = local_t2p_l2092_76ee652a21_217
            value_220 = value_219
            value_221 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_171, value_220, True)
            return value_221
        else:
            pass
        value_222 = local_t2p_l2059_8a28fed5bd_7
        value_223 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l2093_ff2a4a20bf_223 = value_223
        value_225 = local_t2p_l2093_ff2a4a20bf_223
        value_226 = "create"
        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
        value_228 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_225, value_227, True)
        local_t2p_l2094_42c33c169c_228 = value_228
        value_230 = local_t2p_l2093_ff2a4a20bf_223
        value_231 = local_t2p_l2094_42c33c169c_228
        value_232 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_230, value_231, True)
        local_t2p_l2095_3d3e3e9249_232 = value_232
        value_234 = local_t2p_l2095_3d3e3e9249_232
        value_235 = local_t2p_l2093_ff2a4a20bf_223
        value_236 = local_t2p_l2094_42c33c169c_228
        value_237 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175
        value_237 = value_237._value if not value_237._state else value_237.get()
        value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_237, "getPrototypeOf", True)
        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_240 = local_t2p_l2058_19d22b17ee_5
        value_241 = _Cell(value_240)
        value_242 = _Vector([value_241], 1)
        local_t2p_l2096_4af9f99203_242 = _Cell(value_242)
        value_244 = local_t2p_l2096_4af9f99203_242
        value_245 = value_244
        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_238, value_239, value_245, "getPrototypeOf", True, True)
        value_247 = _Cell(value_246)
        value_248 = _Vector([value_247], 1)
        local_t2p_l2097_bcef4ff140_248 = _Cell(value_248)
        value_250 = local_t2p_l2097_bcef4ff140_248
        value_251 = value_250
        value_252 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_234, value_235, value_236, value_251, True)
        value_253 = value_252
        value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_222, value_253, True)
        value_255 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l2098_c450038df6_255 = value_255
        value_257 = local_t2p_l2058_19d22b17ee_5
        value_258 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_257, True)
        local_t2p_l2099_6c4d28240f_258 = value_258
        while True:
            value_260 = local_t2p_l2099_6c4d28240f_258
            value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_260, True)
            value_262 = value_261
            if not value_262:
                break
            try:
                value_263 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                local_t2p_l2100_975617c521_263 = value_263
                value_265 = local_t2p_l2100_975617c521_263
                value_266 = local_t2p_l2099_6c4d28240f_258
                value_267 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_266, True)
                value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_265, value_267, True)
                value_269 = local_t2p_l2059_8a28fed5bd_7
                value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269, True)
                local_t2p_l2101_1e0f983156_270 = value_270
                value_272 = local_t2p_l2100_975617c521_263
                value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272, True)
                local_t2p_l2102_2598e014ed_273 = value_273
                value_275 = local_t2p_l2053_417bc2a860_0
                value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275, True)
                value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_278 = local_t2p_l2058_19d22b17ee_5
                value_279 = local_t2p_l2100_975617c521_263
                value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279, True)
                value_281 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_278, value_280, True)
                value_282 = _Cell(value_281)
                value_283 = _Vector([value_282], 1)
                local_t2p_l2103_5cfb7cc800_283 = _Cell(value_283)
                value_285 = local_t2p_l2103_5cfb7cc800_283
                value_286 = value_285
                value_287 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_276, value_277, value_286, "deepClonePatchValue", True, True)
                local_t2p_l2104_b1b175acc2_287 = value_287
                value_289 = local_t2p_l2101_1e0f983156_270
                value_290 = local_t2p_l2102_2598e014ed_273
                value_291 = local_t2p_l2104_b1b175acc2_287
                value_292 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_289, value_290, value_291, True, True)
                value_293 = local_t2p_l2104_b1b175acc2_287
                value_294 = value_293
                value_295 = value_294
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
        def value_296():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_296()
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7), (state, ))
        value_297 = value_296()
        value_298 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3913", "has", 2.0, "", True, True, value_297, True)
        value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_300 = local_t2p_l2058_19d22b17ee_5
        value_301 = _Cell(value_300)
        value_302 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f
        value_302 = value_302._value if not value_302._state else value_302.get()
        value_303 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_302, "DRAFTABLE", True)
        value_304 = _Cell(value_303)
        value_305 = _Vector([value_301, value_304], 2)
        local_t2p_l2105_801448df85_305 = _Cell(value_305)
        value_307 = local_t2p_l2105_801448df85_305
        value_308 = value_307
        value_309 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_298, value_299, value_308, "has", True, True)
        value_310 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_309, True)
        if value_310:
            value_311 = local_t2p_l2059_8a28fed5bd_7
            value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311, True)
            local_t2p_l2106_051697abad_312 = value_312
            value_314 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f
            value_314 = value_314._value if not value_314._state else value_314.get()
            value_315 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_314, "DRAFTABLE", True)
            local_t2p_l2107_a0cbf44aea_315 = value_315
            value_317 = local_t2p_l2058_19d22b17ee_5
            value_318 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f
            value_318 = value_318._value if not value_318._state else value_318.get()
            value_319 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_318, "DRAFTABLE", True)
            value_320 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_317, value_319, True)
            local_t2p_l2108_9e66f3446d_320 = value_320
            value_322 = local_t2p_l2106_051697abad_312
            value_323 = local_t2p_l2107_a0cbf44aea_315
            value_324 = local_t2p_l2108_9e66f3446d_320
            value_325 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_322, value_323, value_324, True, True)
            value_326 = local_t2p_l2108_9e66f3446d_320
            value_327 = value_326
            value_328 = value_327
        else:
            pass
        value_329 = local_t2p_l2059_8a28fed5bd_7
        value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329, True)
        return value_330
        value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_331
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db(state, local_t2p_l2255_f5ea7e0899_0, local_t2p_l2256_ff1c995bc5_1, local_t2p_l2257_6d9a03741a_2, local_t2p_l2258_4d645b49bd_3, local_t2p_l2259_01420724b8_4, local_t2p_l2260_0b6b92a911_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db"
    if not _by_value:
        local_t2p_l2255_f5ea7e0899_0 = local_t2p_l2255_f5ea7e0899_0._value if not local_t2p_l2255_f5ea7e0899_0._state else local_t2p_l2255_f5ea7e0899_0.get()
        local_t2p_l2256_ff1c995bc5_1 = local_t2p_l2256_ff1c995bc5_1._value if not local_t2p_l2256_ff1c995bc5_1._state else local_t2p_l2256_ff1c995bc5_1.get()
        local_t2p_l2257_6d9a03741a_2 = local_t2p_l2257_6d9a03741a_2._value if not local_t2p_l2257_6d9a03741a_2._state else local_t2p_l2257_6d9a03741a_2.get()
        local_t2p_l2258_4d645b49bd_3 = local_t2p_l2258_4d645b49bd_3._value if not local_t2p_l2258_4d645b49bd_3._state else local_t2p_l2258_4d645b49bd_3.get()
        local_t2p_l2259_01420724b8_4 = local_t2p_l2259_01420724b8_4._value if not local_t2p_l2259_01420724b8_4._state else local_t2p_l2259_01420724b8_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db, unit_2bc0b27e3f94
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db = True
    try:
        value_7 = local_t2p_l2255_f5ea7e0899_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2256_ff1c995bc5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2257_6d9a03741a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2259_01420724b8_4
        value_14 = local_t2p_l2258_4d645b49bd_3
        value_15 = _Cell(value_14)
        value_16 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_75077722c1(state, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458(state, local_t2p_l2421_01107d367e_0, local_t2p_l2422_d11a2ed80d_1, local_t2p_l2423_81d544b1c5_2, local_t2p_l2424_712b84b5cb_3, local_t2p_l2425_df8ff3e925_4, local_t2p_l2426_d559016a14_5, local_t2p_l2427_473be28c5c_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458"
    if not _by_value:
        local_t2p_l2421_01107d367e_0 = local_t2p_l2421_01107d367e_0._value if not local_t2p_l2421_01107d367e_0._state else local_t2p_l2421_01107d367e_0.get()
        local_t2p_l2424_712b84b5cb_3 = local_t2p_l2424_712b84b5cb_3._value if not local_t2p_l2424_712b84b5cb_3._state else local_t2p_l2424_712b84b5cb_3.get()
        local_t2p_l2426_d559016a14_5 = local_t2p_l2426_d559016a14_5._value if not local_t2p_l2426_d559016a14_5._state else local_t2p_l2426_d559016a14_5.get()
        local_t2p_l2427_473be28c5c_6 = local_t2p_l2427_473be28c5c_6._value if not local_t2p_l2427_473be28c5c_6._state else local_t2p_l2427_473be28c5c_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_96befe66df6e, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2428_80b17c7690_8 = value_8
        value_10 = local_t2p_l2428_80b17c7690_8
        value_11 = local_t2p_l2424_712b84b5cb_3
        value_12 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_12, "DRAFT_STATE", True)
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_14, True)
        def value_16():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_16()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_17 = value_16()
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_17, True)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = local_t2p_l2428_80b17c7690_8
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l2429_f0a598bf9f_23 = _Cell(value_23)
        value_25 = local_t2p_l2429_f0a598bf9f_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_26, "latest", True, True)
        local_t2p_l2430_32489bd4f0_27 = value_27
        value_29 = local_t2p_l2430_32489bd4f0_27
        value_30 = "forEach"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l2431_5391f508e6_32 = value_32
        value_34 = local_t2p_l2430_32489bd4f0_27
        value_35 = local_t2p_l2431_5391f508e6_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l2432_aefe558300_36 = value_36
        value_38 = local_t2p_l2432_aefe558300_36
        value_39 = local_t2p_l2430_32489bd4f0_27
        value_40 = local_t2p_l2431_5391f508e6_32
        value_41 = local_t2p_l2421_01107d367e_0
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l2424_712b84b5cb_3
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l2426_d559016a14_5
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l2427_473be28c5c_6
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                value_52 = capture1._value if not capture1._state else capture1.get()
                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                value_54 = _Cell(value_53)
                value_55 = capture2._value if not capture2._state else capture2.get()
                value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                value_57 = _Cell(value_56)
                value_58 = capture3._value if not capture3._state else capture3.get()
                value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                value_60 = _Cell(value_59)
                return value_49(value_51, value_54, value_57, value_60)
            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872), (state, capture0, capture1, capture2, capture3,))
        value_61 = value_49(value_42, value_44, value_46, value_48)
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", False, True, value_61, True)
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l2433_d9b92b555e_64 = _Cell(value_64)
        value_66 = local_t2p_l2433_d9b92b555e_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_67, True)
        value_69 = value_68
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c(state, local_t2p_l2528_f74761ad30_0, local_t2p_l2529_a37789ac0e_1, local_t2p_l2530_56ff12cf1a_2, local_t2p_l2531_6034daefbf_3, local_t2p_l2532_1399c4c736_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c"
    if not _by_value:
        local_t2p_l2528_f74761ad30_0 = local_t2p_l2528_f74761ad30_0._value if not local_t2p_l2528_f74761ad30_0._state else local_t2p_l2528_f74761ad30_0.get()
        local_t2p_l2531_6034daefbf_3 = local_t2p_l2531_6034daefbf_3._value if not local_t2p_l2531_6034daefbf_3._state else local_t2p_l2531_6034daefbf_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c, unit_232313f05355, unit_2bc0b27e3f94, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "iterator", False, True)
        local_t2p_l2533_5b7605ef2d_6 = value_6
        value_8 = local_t2p_l2533_5b7605ef2d_6
        value_9 = local_t2p_l2531_6034daefbf_3
        local_t2p_l2534_59802df045_9 = value_9
        value_11 = local_t2p_l2534_59802df045_9
        value_12 = "keys"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l2535_f6d4c1648e_14 = value_14
        value_16 = local_t2p_l2534_59802df045_9
        value_17 = local_t2p_l2535_f6d4c1648e_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l2536_8bc1e3e160_18 = value_18
        value_20 = local_t2p_l2536_8bc1e3e160_18
        value_21 = local_t2p_l2534_59802df045_9
        value_22 = local_t2p_l2535_f6d4c1648e_14
        value_23 = _Vector([], 0)
        local_t2p_l2537_b88b4154ab_23 = _Cell(value_23)
        value_25 = local_t2p_l2537_b88b4154ab_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_26, True)
        value_28 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_28, True)
        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2538_280bc3d4f9_30 = value_30
        value_32 = local_t2p_l2538_280bc3d4f9_30
        value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "iterator", True)
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_34, True)
        value_36 = local_t2p_l2528_f74761ad30_0
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l2531_6034daefbf_3
        value_39 = _Cell(value_38)
        def value_40(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                value_43 = capture1._value if not capture1._state else capture1.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                return value_40(value_42, value_45)
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10), (state, capture0, capture1,))
        value_46 = value_40(value_37, value_39)
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_46, True)
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27(state, value_32, value_35, value_47, "value", True)
        value_49 = local_t2p_l2538_280bc3d4f9_30
        value_50 = local_t2p_l2528_f74761ad30_0
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l2531_6034daefbf_3
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l2533_5b7605ef2d_6
        value_55 = _Cell(value_54)
        def value_56(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_57 = capture0._value if not capture0._state else capture0.get()
                value_58 = _Cell(value_57)
                value_59 = capture1._value if not capture1._state else capture1.get()
                value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                value_61 = _Cell(value_60)
                value_62 = capture2._value if not capture2._state else capture2.get()
                value_63 = _Cell(value_62)
                return value_56(value_58, value_61, value_63)
            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda), (state, capture0, capture1, capture2,))
        value_64 = value_56(value_51, value_53, value_55)
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "next", 0.0, "", False, True, value_64, True)
        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_49, "next", value_65, True)
        value_67 = local_t2p_l2538_280bc3d4f9_30
        value_68 = value_67
        return value_68
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b(state, local_t2p_l2560_5c25be2b10_0, local_t2p_l2561_a57989ca00_1, local_t2p_l2562_38437dc815_2, local_t2p_l2563_945700f8cb_3, local_t2p_l2564_b16b5e73f4_4, local_t2p_l2565_90f0dea003_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b"
    if not _by_value:
        local_t2p_l2561_a57989ca00_1 = local_t2p_l2561_a57989ca00_1._value if not local_t2p_l2561_a57989ca00_1._state else local_t2p_l2561_a57989ca00_1.get()
        local_t2p_l2562_38437dc815_2 = local_t2p_l2562_38437dc815_2._value if not local_t2p_l2562_38437dc815_2._state else local_t2p_l2562_38437dc815_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "r", False, True)
        local_t2p_l2566_a0bd36453a_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l2567_2b1d7feea3_9 = value_9
        value_11 = local_t2p_l2566_a0bd36453a_7
        value_12 = local_t2p_l2562_38437dc815_2
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        local_t2p_l2568_45b3acf7d9_13 = value_13
        value_15 = local_t2p_l2568_45b3acf7d9_13
        value_16 = "next"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l2569_1d1a1e4247_18 = value_18
        value_20 = local_t2p_l2568_45b3acf7d9_13
        value_21 = local_t2p_l2569_1d1a1e4247_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l2570_dcb02b1c23_22 = value_22
        value_24 = local_t2p_l2570_dcb02b1c23_22
        value_25 = local_t2p_l2568_45b3acf7d9_13
        value_26 = local_t2p_l2569_1d1a1e4247_18
        value_27 = _Vector([], 0)
        local_t2p_l2571_ed79840e72_27 = _Cell(value_27)
        value_29 = local_t2p_l2571_ed79840e72_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_30, True)
        value_32 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_32, True)
        value_34 = local_t2p_l2566_a0bd36453a_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "done", True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_38 = local_t2p_l2566_a0bd36453a_7
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
            return value_39
        else:
            pass
        value_40 = local_t2p_l2567_2b1d7feea3_9
        value_41 = local_t2p_l2561_a57989ca00_1
        local_t2p_l2572_c284b25096_41 = value_41
        value_43 = local_t2p_l2572_c284b25096_41
        value_44 = "get"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l2573_0f832ae1f2_46 = value_46
        value_48 = local_t2p_l2572_c284b25096_41
        value_49 = local_t2p_l2573_0f832ae1f2_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l2574_1685376ba2_50 = value_50
        value_52 = local_t2p_l2574_1685376ba2_50
        value_53 = local_t2p_l2572_c284b25096_41
        value_54 = local_t2p_l2573_0f832ae1f2_46
        value_55 = local_t2p_l2566_a0bd36453a_7
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "value", True)
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_58], 1)
        local_t2p_l2575_ec1aeecb31_59 = _Cell(value_59)
        value_61 = local_t2p_l2575_ec1aeecb31_59
        value_62 = value_61
        value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_62, True)
        value_64 = value_63
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_64, True)
        value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2576_19fa634d29_66 = value_66
        value_68 = local_t2p_l2576_19fa634d29_66
        value_69 = False
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_68, "done", value_70, True)
        value_72 = local_t2p_l2576_19fa634d29_66
        value_73 = local_t2p_l2566_a0bd36453a_7
        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "value", True)
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l2567_2b1d7feea3_9
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        value_79 = _Cell(value_78)
        value_80 = _Vector([value_76, value_79], 2)
        local_t2p_l2577_5dbd7d6354_80 = _Cell(value_80)
        value_82 = local_t2p_l2577_5dbd7d6354_80
        value_83 = value_82
        value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_83, True)
        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "value", value_84, True)
        value_86 = local_t2p_l2576_19fa634d29_66
        value_87 = value_86
        return value_87
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_88
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59(state, local_t2p_l2709_eb56a9f3e5_0, local_t2p_l2710_67b7d7cf94_1, local_t2p_l2711_8a6a3db1e7_2, local_t2p_l2712_173d379e21_3, local_t2p_l2713_4d73d1a0a8_4, local_t2p_l2714_5f09b40455_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59"
    if not _by_value:
        local_t2p_l2709_eb56a9f3e5_0 = local_t2p_l2709_eb56a9f3e5_0._value if not local_t2p_l2709_eb56a9f3e5_0._state else local_t2p_l2709_eb56a9f3e5_0.get()
        local_t2p_l2710_67b7d7cf94_1 = local_t2p_l2710_67b7d7cf94_1._value if not local_t2p_l2710_67b7d7cf94_1._state else local_t2p_l2710_67b7d7cf94_1.get()
        local_t2p_l2711_8a6a3db1e7_2 = local_t2p_l2711_8a6a3db1e7_2._value if not local_t2p_l2711_8a6a3db1e7_2._state else local_t2p_l2711_8a6a3db1e7_2.get()
        local_t2p_l2712_173d379e21_3 = local_t2p_l2712_173d379e21_3._value if not local_t2p_l2712_173d379e21_3._state else local_t2p_l2712_173d379e21_3.get()
        local_t2p_l2713_4d73d1a0a8_4 = local_t2p_l2713_4d73d1a0a8_4._value if not local_t2p_l2713_4d73d1a0a8_4._state else local_t2p_l2713_4d73d1a0a8_4.get()
        local_t2p_l2714_5f09b40455_5 = local_t2p_l2714_5f09b40455_5._value if not local_t2p_l2714_5f09b40455_5._state else local_t2p_l2714_5f09b40455_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59, unit_51fda80c043a, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59 = True
    try:
        value_7 = local_t2p_l2709_eb56a9f3e5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2710_67b7d7cf94_1
        value_10 = local_t2p_l2711_8a6a3db1e7_2
        value_11 = local_t2p_l2713_4d73d1a0a8_4
        value_12 = local_t2p_l2712_173d379e21_3
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2714_5f09b40455_5
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58(state, value_8, value_9, value_10, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934(state, local_t2p_l2823_0fa3890b04_0, local_t2p_l2824_d54d396d1b_1, local_t2p_l2825_7f01bf7a72_2, local_t2p_l2826_4d5ee6d41e_3, local_t2p_l2827_437ffdb266_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934"
    if not _by_value:
        local_t2p_l2826_4d5ee6d41e_3 = local_t2p_l2826_4d5ee6d41e_3._value if not local_t2p_l2826_4d5ee6d41e_3._state else local_t2p_l2826_4d5ee6d41e_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934 = True
    try:
        value_6 = local_t2p_l2826_4d5ee6d41e_3
        local_t2p_l2828_43e9d7cc39_6 = value_6
        value_8 = local_t2p_l2828_43e9d7cc39_6
        value_9 = "values"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2829_46c3f3d9ea_11 = value_11
        value_13 = local_t2p_l2828_43e9d7cc39_6
        value_14 = local_t2p_l2829_46c3f3d9ea_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2830_06e9b8a91d_15 = value_15
        value_17 = local_t2p_l2830_06e9b8a91d_15
        value_18 = local_t2p_l2828_43e9d7cc39_6
        value_19 = local_t2p_l2829_46c3f3d9ea_11
        value_20 = _Vector([], 0)
        local_t2p_l2831_ff698e289d_20 = _Cell(value_20)
        value_22 = local_t2p_l2831_ff698e289d_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c(state, local_t2p_l2892_29ce2b5977_0, local_t2p_l2893_68e7608564_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c"
    if not _by_value:
        local_t2p_l2892_29ce2b5977_0 = local_t2p_l2892_29ce2b5977_0._value if not local_t2p_l2892_29ce2b5977_0._state else local_t2p_l2892_29ce2b5977_0.get()
        local_t2p_l2893_68e7608564_1 = local_t2p_l2893_68e7608564_1._value if not local_t2p_l2893_68e7608564_1._state else local_t2p_l2893_68e7608564_1.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c, unit_014911dcc996, unit_2bc0b27e3f94, unit_51fda80c043a, unit_609a8d483fcd, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_92e2750ee2ae, unit_96befe66df6e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e12c1b0cf352, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "DraftSet", False, True)
        local_t2p_l2894_69d91519a4_3 = value_3
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        local_t2p_l2895_343d458a8a_5 = value_5
        value_7 = local_t2p_l2894_69d91519a4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2892_29ce2b5977_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2893_68e7608564_1
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2895_343d458a8a_5
        value_14 = _Cell(value_13)
        def value_15(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6):
                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                value_22 = capture3._value if not capture3._state else capture3.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                return value_15(value_17, value_19, value_21, value_24)
            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65), (state, capture0, capture1, capture2, capture3,))
        value_25 = value_15(value_8, value_10, value_12, value_14)
        value_26 = local_t2p_l2895_343d458a8a_5
        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "DraftSet", value_25, value_26, True)
        local_t2p_l2896_f91db88369_27 = value_27
        value_29 = local_t2p_l2896_f91db88369_27
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "prototype", True)
        local_t2p_l2897_7dd120dcba_30 = value_30
        value_32 = local_t2p_l2897_7dd120dcba_30
        value_33 = local_t2p_l2894_69d91519a4_3
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l2892_29ce2b5977_0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l2893_68e7608564_1
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l2895_343d458a8a_5
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _Cell(value_42)
                value_44 = capture1._value if not capture1._state else capture1.get()
                value_45 = _Cell(value_44)
                value_46 = capture2._value if not capture2._state else capture2.get()
                value_47 = _Cell(value_46)
                value_48 = capture3._value if not capture3._state else capture3.get()
                value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                value_50 = _Cell(value_49)
                return value_41(value_43, value_45, value_47, value_50)
            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9), (state, capture0, capture1, capture2, capture3,))
        value_51 = value_41(value_34, value_36, value_38, value_40)
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_51, True)
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_32, "size", value_52, value_53, False, True)
        value_55 = local_t2p_l2897_7dd120dcba_30
        value_56 = local_t2p_l2894_69d91519a4_3
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l2892_29ce2b5977_0
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l2893_68e7608564_1
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l2895_343d458a8a_5
        value_63 = _Cell(value_62)
        def value_64(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _Cell(value_65)
                value_67 = capture1._value if not capture1._state else capture1.get()
                value_68 = _Cell(value_67)
                value_69 = capture2._value if not capture2._state else capture2.get()
                value_70 = _Cell(value_69)
                value_71 = capture3._value if not capture3._state else capture3.get()
                value_72 = _storage._copy_e18b50ad06c684(value_71, True)
                value_73 = _Cell(value_72)
                return value_64(value_66, value_68, value_70, value_73)
            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263), (state, capture0, capture1, capture2, capture3,))
        value_74 = value_64(value_57, value_59, value_61, value_63)
        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "has", 1.0, value_74, True)
        value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_55, "has", value_75, True)
        value_77 = local_t2p_l2897_7dd120dcba_30
        value_78 = local_t2p_l2894_69d91519a4_3
        value_79 = _Cell(value_78)
        value_80 = local_t2p_l2892_29ce2b5977_0
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l2893_68e7608564_1
        value_83 = _Cell(value_82)
        value_84 = local_t2p_l2895_343d458a8a_5
        value_85 = _Cell(value_84)
        def value_86(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_87 = capture0._value if not capture0._state else capture0.get()
                value_88 = _Cell(value_87)
                value_89 = capture1._value if not capture1._state else capture1.get()
                value_90 = _Cell(value_89)
                value_91 = capture2._value if not capture2._state else capture2.get()
                value_92 = _Cell(value_91)
                value_93 = capture3._value if not capture3._state else capture3.get()
                value_94 = _storage._copy_e18b50ad06c684(value_93, True)
                value_95 = _Cell(value_94)
                return value_86(value_88, value_90, value_92, value_95)
            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59), (state, capture0, capture1, capture2, capture3,))
        value_96 = value_86(value_79, value_81, value_83, value_85)
        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "add", 1.0, value_96, True)
        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_77, "add", value_97, True)
        value_99 = local_t2p_l2897_7dd120dcba_30
        value_100 = local_t2p_l2894_69d91519a4_3
        value_101 = _Cell(value_100)
        value_102 = local_t2p_l2892_29ce2b5977_0
        value_103 = _Cell(value_102)
        value_104 = local_t2p_l2893_68e7608564_1
        value_105 = _Cell(value_104)
        value_106 = local_t2p_l2895_343d458a8a_5
        value_107 = _Cell(value_106)
        def value_108(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_109 = capture0._value if not capture0._state else capture0.get()
                value_110 = _Cell(value_109)
                value_111 = capture1._value if not capture1._state else capture1.get()
                value_112 = _Cell(value_111)
                value_113 = capture2._value if not capture2._state else capture2.get()
                value_114 = _Cell(value_113)
                value_115 = capture3._value if not capture3._state else capture3.get()
                value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                value_117 = _Cell(value_116)
                return value_108(value_110, value_112, value_114, value_117)
            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745), (state, capture0, capture1, capture2, capture3,))
        value_118 = value_108(value_101, value_103, value_105, value_107)
        value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "delete", 1.0, value_118, True)
        value_120 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_99, "delete", value_119, True)
        value_121 = local_t2p_l2897_7dd120dcba_30
        value_122 = local_t2p_l2894_69d91519a4_3
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l2892_29ce2b5977_0
        value_125 = _Cell(value_124)
        value_126 = local_t2p_l2893_68e7608564_1
        value_127 = _Cell(value_126)
        value_128 = local_t2p_l2895_343d458a8a_5
        value_129 = _Cell(value_128)
        def value_130(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_131 = capture0._value if not capture0._state else capture0.get()
                value_132 = _Cell(value_131)
                value_133 = capture1._value if not capture1._state else capture1.get()
                value_134 = _Cell(value_133)
                value_135 = capture2._value if not capture2._state else capture2.get()
                value_136 = _Cell(value_135)
                value_137 = capture3._value if not capture3._state else capture3.get()
                value_138 = _storage._copy_e18b50ad06c684(value_137, True)
                value_139 = _Cell(value_138)
                return value_130(value_132, value_134, value_136, value_139)
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053), (state, capture0, capture1, capture2, capture3,))
        value_140 = value_130(value_123, value_125, value_127, value_129)
        value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "clear", 0.0, value_140, True)
        value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_121, "clear", value_141, True)
        value_143 = local_t2p_l2897_7dd120dcba_30
        value_144 = local_t2p_l2894_69d91519a4_3
        value_145 = _Cell(value_144)
        value_146 = local_t2p_l2892_29ce2b5977_0
        value_147 = _Cell(value_146)
        value_148 = local_t2p_l2893_68e7608564_1
        value_149 = _Cell(value_148)
        value_150 = local_t2p_l2895_343d458a8a_5
        value_151 = _Cell(value_150)
        def value_152(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_153 = capture0._value if not capture0._state else capture0.get()
                value_154 = _Cell(value_153)
                value_155 = capture1._value if not capture1._state else capture1.get()
                value_156 = _Cell(value_155)
                value_157 = capture2._value if not capture2._state else capture2.get()
                value_158 = _Cell(value_157)
                value_159 = capture3._value if not capture3._state else capture3.get()
                value_160 = _storage._copy_e18b50ad06c684(value_159, True)
                value_161 = _Cell(value_160)
                return value_152(value_154, value_156, value_158, value_161)
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649), (state, capture0, capture1, capture2, capture3,))
        value_162 = value_152(value_145, value_147, value_149, value_151)
        value_163 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "values", 0.0, value_162, True)
        value_164 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_143, "values", value_163, True)
        value_165 = local_t2p_l2897_7dd120dcba_30
        value_166 = local_t2p_l2894_69d91519a4_3
        value_167 = _Cell(value_166)
        value_168 = local_t2p_l2892_29ce2b5977_0
        value_169 = _Cell(value_168)
        value_170 = local_t2p_l2893_68e7608564_1
        value_171 = _Cell(value_170)
        value_172 = local_t2p_l2895_343d458a8a_5
        value_173 = _Cell(value_172)
        def value_174(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_175 = capture0._value if not capture0._state else capture0.get()
                value_176 = _Cell(value_175)
                value_177 = capture1._value if not capture1._state else capture1.get()
                value_178 = _Cell(value_177)
                value_179 = capture2._value if not capture2._state else capture2.get()
                value_180 = _Cell(value_179)
                value_181 = capture3._value if not capture3._state else capture3.get()
                value_182 = _storage._copy_e18b50ad06c684(value_181, True)
                value_183 = _Cell(value_182)
                return value_174(value_176, value_178, value_180, value_183)
            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae), (state, capture0, capture1, capture2, capture3,))
        value_184 = value_174(value_167, value_169, value_171, value_173)
        value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "entries", 0.0, value_184, True)
        value_186 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_165, "entries", value_185, True)
        value_187 = local_t2p_l2897_7dd120dcba_30
        value_188 = local_t2p_l2894_69d91519a4_3
        value_189 = _Cell(value_188)
        value_190 = local_t2p_l2892_29ce2b5977_0
        value_191 = _Cell(value_190)
        value_192 = local_t2p_l2893_68e7608564_1
        value_193 = _Cell(value_192)
        value_194 = local_t2p_l2895_343d458a8a_5
        value_195 = _Cell(value_194)
        def value_196(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_197 = capture0._value if not capture0._state else capture0.get()
                value_198 = _Cell(value_197)
                value_199 = capture1._value if not capture1._state else capture1.get()
                value_200 = _Cell(value_199)
                value_201 = capture2._value if not capture2._state else capture2.get()
                value_202 = _Cell(value_201)
                value_203 = capture3._value if not capture3._state else capture3.get()
                value_204 = _storage._copy_e18b50ad06c684(value_203, True)
                value_205 = _Cell(value_204)
                return value_196(value_198, value_200, value_202, value_205)
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259), (state, capture0, capture1, capture2, capture3,))
        value_206 = value_196(value_189, value_191, value_193, value_195)
        value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "keys", 0.0, value_206, True)
        value_208 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_187, "keys", value_207, True)
        value_209 = local_t2p_l2897_7dd120dcba_30
        value_210 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_210 = value_210._value if not value_210._state else value_210.get()
        value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_210, "DRAFT_STATE", True)
        value_212 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_212, "iterator", True)
        value_214 = value_213
        value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_214, True)
        value_216 = local_t2p_l2894_69d91519a4_3
        value_217 = _Cell(value_216)
        value_218 = local_t2p_l2892_29ce2b5977_0
        value_219 = _Cell(value_218)
        value_220 = local_t2p_l2893_68e7608564_1
        value_221 = _Cell(value_220)
        value_222 = local_t2p_l2895_343d458a8a_5
        value_223 = _Cell(value_222)
        def value_224(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_225 = capture0._value if not capture0._state else capture0.get()
                value_226 = _Cell(value_225)
                value_227 = capture1._value if not capture1._state else capture1.get()
                value_228 = _Cell(value_227)
                value_229 = capture2._value if not capture2._state else capture2.get()
                value_230 = _Cell(value_229)
                value_231 = capture3._value if not capture3._state else capture3.get()
                value_232 = _storage._copy_e18b50ad06c684(value_231, True)
                value_233 = _Cell(value_232)
                return value_224(value_226, value_228, value_230, value_233)
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf), (state, capture0, capture1, capture2, capture3,))
        value_234 = value_224(value_217, value_219, value_221, value_223)
        value_235 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 0.0, value_234, True)
        value_236 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_209, value_215, value_235, "method", True)
        value_237 = local_t2p_l2897_7dd120dcba_30
        value_238 = local_t2p_l2894_69d91519a4_3
        value_239 = _Cell(value_238)
        value_240 = local_t2p_l2892_29ce2b5977_0
        value_241 = _Cell(value_240)
        value_242 = local_t2p_l2893_68e7608564_1
        value_243 = _Cell(value_242)
        value_244 = local_t2p_l2895_343d458a8a_5
        value_245 = _Cell(value_244)
        def value_246(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_247 = capture0._value if not capture0._state else capture0.get()
                value_248 = _Cell(value_247)
                value_249 = capture1._value if not capture1._state else capture1.get()
                value_250 = _Cell(value_249)
                value_251 = capture2._value if not capture2._state else capture2.get()
                value_252 = _Cell(value_251)
                value_253 = capture3._value if not capture3._state else capture3.get()
                value_254 = _storage._copy_e18b50ad06c684(value_253, True)
                value_255 = _Cell(value_254)
                return value_246(value_248, value_250, value_252, value_255)
            return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62), (state, capture0, capture1, capture2, capture3,))
        value_256 = value_246(value_239, value_241, value_243, value_245)
        value_257 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "forEach", 2.0, value_256, True)
        value_258 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_237, "forEach", value_257, True)
        value_259 = local_t2p_l2894_69d91519a4_3
        value_260 = local_t2p_l2896_f91db88369_27
        value_261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_259, value_260, True)
        value_262 = local_t2p_l2896_f91db88369_27
        value_263 = value_262
        return value_263
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "dontMutateMethodOverride", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
