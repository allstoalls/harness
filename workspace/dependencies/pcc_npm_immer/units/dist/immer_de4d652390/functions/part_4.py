# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3, local_t2p_l153_32630c5be0_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627"
    if not _by_value:
        local_t2p_l152_3241db987f_3 = local_t2p_l152_3241db987f_3._value if not local_t2p_l152_3241db987f_3._state else local_t2p_l152_3241db987f_3.get()
        local_t2p_l153_32630c5be0_4 = local_t2p_l153_32630c5be0_4._value if not local_t2p_l153_32630c5be0_4._state else local_t2p_l153_32630c5be0_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627 = True
    try:
        value_6 = local_t2p_l152_3241db987f_3
        value_7 = local_t2p_l153_32630c5be0_4
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l152_3241db987f_3
            value_13 = 0.0
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_14, True)
            value_16 = not (value_15)
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
            local_t2p_l154_d6377fcd0c_18 = value_18
            value_20 = local_t2p_l154_d6377fcd0c_18
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
            if value_21:
                value_23 = local_t2p_l154_d6377fcd0c_18
                value_22 = value_23
            else:
                value_24 = 1.0
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
                value_26 = local_t2p_l152_3241db987f_3
                value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_25, value_26, True)
                value_28 = 1.0
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
                value_30 = local_t2p_l153_32630c5be0_4
                value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_29, value_30, True)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_27, value_31, True)
                value_33 = value_32
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                value_22 = value_34
            value_35 = value_22
            return value_35
        else:
            value_36 = local_t2p_l152_3241db987f_3
            value_37 = local_t2p_l152_3241db987f_3
            value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_36, value_37, True)
            value_39 = not (value_38)
            value_40 = value_39
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
            local_t2p_l155_a896252f35_41 = value_41
            value_43 = local_t2p_l155_a896252f35_41
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
            if value_44:
                value_46 = local_t2p_l153_32630c5be0_4
                value_47 = local_t2p_l153_32630c5be0_4
                value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_46, value_47, True)
                value_49 = not (value_48)
                value_50 = value_49
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                value_45 = value_51
            else:
                value_52 = local_t2p_l155_a896252f35_41
                value_45 = value_52
            value_53 = value_45
            return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6"
    if not _by_value:
        local_t2p_l163_2b47db7f96_3 = local_t2p_l163_2b47db7f96_3._value if not local_t2p_l163_2b47db7f96_3._state else local_t2p_l163_2b47db7f96_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6 = True
    try:
        value_5 = local_t2p_l163_2b47db7f96_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        return value_9
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4(state, local_t2p_l276_55f02fefb6_0, local_t2p_l277_0aa4415d08_1, local_t2p_l278_ed361bf816_2, local_t2p_l279_6d31a1df08_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4"
    if not _by_value:
        local_t2p_l279_6d31a1df08_3 = local_t2p_l279_6d31a1df08_3._value if not local_t2p_l279_6d31a1df08_3._state else local_t2p_l279_6d31a1df08_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4, unit_014911dcc996, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "plugin", False, True)
        local_t2p_l280_ccb2842d97_5 = value_5
        value_7 = local_t2p_l280_ccb2842d97_5
        value_8 = state.global____npm_cache_packages_77ff974cddf37ce0f2_0ceb060b8a
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "plugins", True)
        value_10 = local_t2p_l279_6d31a1df08_3
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_11, True)
        value_13 = local_t2p_l280_ccb2842d97_5
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        value_16 = not (value_15)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            def value_20():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_20()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_21 = value_20()
            value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_21, True)
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = 0.0
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l279_6d31a1df08_3
            value_28 = _Cell(value_27)
            value_29 = _Vector([value_26, value_28], 2)
            local_t2p_l281_864fd093f5_29 = _Cell(value_29)
            value_31 = local_t2p_l281_864fd093f5_29
            value_32 = value_31
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_32, "die", True, True)
        else:
            pass
        value_34 = local_t2p_l280_ccb2842d97_5
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f(state, local_t2p_l633_e0a42c7c9f_0, local_t2p_l634_a026369f9e_1, local_t2p_l635_82f0ee5a18_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f, unit_014911dcc996, unit_232313f05355, unit_29c5323b51b8, unit_36bf0d881db7, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e12c1b0cf352, unit_f240a93cc29d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "generatePatches_", True, True)
        local_t2p_l636_6650c94c34_4 = value_4
        value_6 = local_t2p_l636_6650c94c34_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_7, True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "generateArrayPatches", True, True)
        local_t2p_l637_47b830c661_9 = value_9
        value_11 = local_t2p_l637_47b830c661_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "generatePatchesFromAssigned", True, True)
        local_t2p_l638_6444e06f1d_14 = value_14
        value_16 = local_t2p_l638_6444e06f1d_14
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_17, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "generateSetPatches", True, True)
        local_t2p_l639_d53044111a_19 = value_19
        value_21 = local_t2p_l639_d53044111a_19
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_22, True)
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "generateReplacementPatches_", True, True)
        local_t2p_l640_85f8367caa_24 = value_24
        value_26 = local_t2p_l640_85f8367caa_24
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_27, True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "applyPatches_", True, True)
        local_t2p_l641_85da2fe7a1_29 = value_29
        value_31 = local_t2p_l641_85da2fe7a1_29
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_32, True)
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "deepClonePatchValue", True, True)
        local_t2p_l642_998f1173c8_34 = value_34
        value_36 = local_t2p_l642_998f1173c8_34
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_37, True)
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "clonePatchValueIfNeeded", True, True)
        local_t2p_l643_9b82357b6d_39 = value_39
        value_41 = local_t2p_l643_9b82357b6d_39
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_42, True)
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "errorOffset", False, True)
        local_t2p_l644_1fb6468999_44 = value_44
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "REPLACE", False, True)
        local_t2p_l645_e74e9d1d11_46 = value_46
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ADD", False, True)
        local_t2p_l646_9f9576e58c_48 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "REMOVE", False, True)
        local_t2p_l647_f7fab69391_50 = value_50
        value_52 = local_t2p_l636_6650c94c34_4
        value_53 = local_t2p_l637_47b830c661_9
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l638_6444e06f1d_14
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l639_d53044111a_19
        value_58 = _Cell(value_57)
        def value_59(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_60 = capture0._value if not capture0._state else capture0.get()
                value_61 = _Cell(value_60)
                value_62 = capture1._value if not capture1._state else capture1.get()
                value_63 = _Cell(value_62)
                value_64 = capture2._value if not capture2._state else capture2.get()
                value_65 = _Cell(value_64)
                return value_59(value_61, value_63, value_65)
            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0), (state, capture0, capture1, capture2,))
        value_66 = value_59(value_54, value_56, value_58)
        value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "generatePatches_", 4.0, "", True, True, value_66, True)
        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_52, value_67, True)
        value_69 = local_t2p_l637_47b830c661_9
        value_70 = local_t2p_l645_e74e9d1d11_46
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l646_9f9576e58c_48
        value_73 = _Cell(value_72)
        value_74 = local_t2p_l647_f7fab69391_50
        value_75 = _Cell(value_74)
        value_76 = local_t2p_l643_9b82357b6d_39
        value_77 = _Cell(value_76)
        def value_78(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_79 = capture0._value if not capture0._state else capture0.get()
                value_80 = _Cell(value_79)
                value_81 = capture1._value if not capture1._state else capture1.get()
                value_82 = _Cell(value_81)
                value_83 = capture2._value if not capture2._state else capture2.get()
                value_84 = _Cell(value_83)
                value_85 = capture3._value if not capture3._state else capture3.get()
                value_86 = _Cell(value_85)
                return value_78(value_80, value_82, value_84, value_86)
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d), (state, capture0, capture1, capture2, capture3,))
        value_87 = value_78(value_71, value_73, value_75, value_77)
        value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "generateArrayPatches", 4.0, "", True, True, value_87, True)
        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_69, value_88, True)
        value_90 = local_t2p_l638_6444e06f1d_14
        value_91 = local_t2p_l645_e74e9d1d11_46
        value_92 = _Cell(value_91)
        value_93 = local_t2p_l646_9f9576e58c_48
        value_94 = _Cell(value_93)
        value_95 = local_t2p_l647_f7fab69391_50
        value_96 = _Cell(value_95)
        value_97 = local_t2p_l643_9b82357b6d_39
        value_98 = _Cell(value_97)
        def value_99(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_100 = capture0._value if not capture0._state else capture0.get()
                value_101 = _Cell(value_100)
                value_102 = capture1._value if not capture1._state else capture1.get()
                value_103 = _Cell(value_102)
                value_104 = capture2._value if not capture2._state else capture2.get()
                value_105 = _Cell(value_104)
                value_106 = capture3._value if not capture3._state else capture3.get()
                value_107 = _Cell(value_106)
                return value_99(value_101, value_103, value_105, value_107)
            return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c), (state, capture0, capture1, capture2, capture3,))
        value_108 = value_99(value_92, value_94, value_96, value_98)
        value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "generatePatchesFromAssigned", 4.0, "", True, True, value_108, True)
        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_90, value_109, True)
        value_111 = local_t2p_l639_d53044111a_19
        value_112 = local_t2p_l646_9f9576e58c_48
        value_113 = _Cell(value_112)
        value_114 = local_t2p_l647_f7fab69391_50
        value_115 = _Cell(value_114)
        def value_116(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_117 = capture0._value if not capture0._state else capture0.get()
                value_118 = _Cell(value_117)
                value_119 = capture1._value if not capture1._state else capture1.get()
                value_120 = _Cell(value_119)
                return value_116(value_118, value_120)
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f), (state, capture0, capture1,))
        value_121 = value_116(value_113, value_115)
        value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "generateSetPatches", 4.0, "", True, True, value_121, True)
        value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_111, value_122, True)
        value_124 = local_t2p_l640_85f8367caa_24
        value_125 = local_t2p_l645_e74e9d1d11_46
        value_126 = _Cell(value_125)
        def value_127(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_128 = capture0._value if not capture0._state else capture0.get()
                value_129 = _Cell(value_128)
                return value_127(value_129)
            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e), (state, capture0,))
        value_130 = value_127(value_126)
        value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "generateReplacementPatches_", 4.0, "", True, True, value_130, True)
        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_124, value_131, True)
        value_133 = local_t2p_l641_85da2fe7a1_29
        value_134 = local_t2p_l644_1fb6468999_44
        value_135 = _Cell(value_134)
        value_136 = local_t2p_l645_e74e9d1d11_46
        value_137 = _Cell(value_136)
        value_138 = local_t2p_l646_9f9576e58c_48
        value_139 = _Cell(value_138)
        value_140 = local_t2p_l647_f7fab69391_50
        value_141 = _Cell(value_140)
        value_142 = local_t2p_l642_998f1173c8_34
        value_143 = _Cell(value_142)
        def value_144(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_145 = capture0._value if not capture0._state else capture0.get()
                value_146 = _Cell(value_145)
                value_147 = capture1._value if not capture1._state else capture1.get()
                value_148 = _Cell(value_147)
                value_149 = capture2._value if not capture2._state else capture2.get()
                value_150 = _Cell(value_149)
                value_151 = capture3._value if not capture3._state else capture3.get()
                value_152 = _Cell(value_151)
                value_153 = capture4._value if not capture4._state else capture4.get()
                value_154 = _Cell(value_153)
                return value_144(value_146, value_148, value_150, value_152, value_154)
            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f), (state, capture0, capture1, capture2, capture3, capture4,))
        value_155 = value_144(value_135, value_137, value_139, value_141, value_143)
        value_156 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "applyPatches_", 2.0, "", True, True, value_155, True)
        value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_133, value_156, True)
        value_158 = local_t2p_l642_998f1173c8_34
        value_159 = local_t2p_l642_998f1173c8_34
        value_160 = _Cell(value_159)
        def value_161(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_162 = capture0._value if not capture0._state else capture0.get()
                value_163 = _Cell(value_162)
                return value_161(value_163)
            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d), (state, capture0,))
        value_164 = value_161(value_160)
        value_165 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "deepClonePatchValue", 1.0, "", True, True, value_164, True)
        value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_158, value_165, True)
        value_167 = local_t2p_l643_9b82357b6d_39
        value_168 = local_t2p_l642_998f1173c8_34
        value_169 = _Cell(value_168)
        def value_170(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_171 = capture0._value if not capture0._state else capture0.get()
                value_172 = _Cell(value_171)
                return value_170(value_172)
            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca), (state, capture0,))
        value_173 = value_170(value_169)
        value_174 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "clonePatchValueIfNeeded", 1.0, "", True, True, value_173, True)
        value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_167, value_174, True)
        value_176 = local_t2p_l644_1fb6468999_44
        value_177 = 16.0
        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_177,))
        value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_176, value_178, True)
        value_180 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f
        value_180 = value_180._value if not value_180._state else value_180.get()
        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_180, "NODE_ENV", True)
        value_182 = "production"
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
        value_184 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_181, value_183, True)
        value_185 = not (value_184)
        value_186 = value_185
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_186,))
        value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_187, True)
        if value_188:
            value_189 = state.global____npm_cache_packages_77ff974cddf37ce0f2_a478fc89a0
            value_189 = value_189._value if not value_189._state else value_189.get()
            value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_189, "errors", True)
            local_t2p_l648_ad779565a6_190 = value_190
            value_192 = local_t2p_l648_ad779565a6_190
            value_193 = "push"
            value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
            value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_192, value_194, True)
            local_t2p_l649_05842a0753_195 = value_195
            value_197 = local_t2p_l648_ad779565a6_190
            value_198 = local_t2p_l649_05842a0753_195
            value_199 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_197, value_198, True)
            local_t2p_l650_18d74559bc_199 = value_199
            value_201 = local_t2p_l650_18d74559bc_199
            value_202 = local_t2p_l648_ad779565a6_190
            value_203 = local_t2p_l649_05842a0753_195
            value_204 = "Sets cannot have \"replace\" patches."
            value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
            value_206 = _Cell(value_205)
            def value_207():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_207()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d), (state, ))
            value_208 = value_207()
            value_209 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", True, True, value_208, True)
            value_210 = _Cell(value_209)
            def value_211():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_211()
                return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419), (state, ))
            value_212 = value_211()
            value_213 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", True, True, value_212, True)
            value_214 = _Cell(value_213)
            value_215 = "Patching reserved attributes like __proto__, prototype and constructor is not allowed"
            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
            value_217 = _Cell(value_216)
            value_218 = _Vector([value_206, value_210, value_214, value_217], 4)
            local_t2p_l651_34cfb1359f_218 = _Cell(value_218)
            value_220 = local_t2p_l651_34cfb1359f_218
            value_221 = value_220
            value_222 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_201, value_202, value_203, value_221, True)
            value_223 = value_222
        else:
            pass
        value_224 = local_t2p_l645_e74e9d1d11_46
        value_225 = "replace"
        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
        value_227 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_224, value_226, True)
        value_228 = local_t2p_l646_9f9576e58c_48
        value_229 = "add"
        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_229,))
        value_231 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_228, value_230, True)
        value_232 = local_t2p_l647_f7fab69391_50
        value_233 = "remove"
        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
        value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_232, value_234, True)
        def value_236():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_236()
            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b), (state, ))
        value_237 = value_236()
        value_238 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6783", "loadPlugin", 2.0, "", True, True, value_237, True)
        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_240 = "Patches"
        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
        value_242 = _Cell(value_241)
        value_243 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l652_5894f26a25_243 = value_243
        value_245 = local_t2p_l652_5894f26a25_243
        value_246 = local_t2p_l641_85da2fe7a1_29
        value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_246, True)
        value_248 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_245, "applyPatches_", value_247, True)
        value_249 = local_t2p_l652_5894f26a25_243
        value_250 = local_t2p_l636_6650c94c34_4
        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250, True)
        value_252 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_249, "generatePatches_", value_251, True)
        value_253 = local_t2p_l652_5894f26a25_243
        value_254 = local_t2p_l640_85f8367caa_24
        value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254, True)
        value_256 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_253, "generateReplacementPatches_", value_255, True)
        value_257 = local_t2p_l652_5894f26a25_243
        value_258 = value_257
        value_259 = _Cell(value_258)
        value_260 = _Vector([value_242, value_259], 2)
        local_t2p_l653_07b27e793e_260 = _Cell(value_260)
        value_262 = local_t2p_l653_07b27e793e_260
        value_263 = value_262
        value_264 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_238, value_239, value_263, "loadPlugin", True, True)
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_265
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd"
    if not _by_value:
        local_t2p_l832_11000a4a39_0 = local_t2p_l832_11000a4a39_0._value if not local_t2p_l832_11000a4a39_0._state else local_t2p_l832_11000a4a39_0.get()
        local_t2p_l833_1647a4a6e9_1 = local_t2p_l833_1647a4a6e9_1._value if not local_t2p_l833_1647a4a6e9_1._state else local_t2p_l833_1647a4a6e9_1.get()
        local_t2p_l835_11a38ffe53_3 = local_t2p_l835_11a38ffe53_3._value if not local_t2p_l835_11a38ffe53_3._state else local_t2p_l835_11a38ffe53_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, unit_51fda80c043a, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd = True
    try:
        value_5 = local_t2p_l833_1647a4a6e9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l835_11a38ffe53_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l832_11000a4a39_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l835_11a38ffe53_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236(state, local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236"
    if not _by_value:
        local_t2p_l849_f06c4e3c00_0 = local_t2p_l849_f06c4e3c00_0._value if not local_t2p_l849_f06c4e3c00_0._state else local_t2p_l849_f06c4e3c00_0.get()
        local_t2p_l850_0b696ecda2_1 = local_t2p_l850_0b696ecda2_1._value if not local_t2p_l850_0b696ecda2_1._state else local_t2p_l850_0b696ecda2_1.get()
        local_t2p_l852_424eb2d74c_3 = local_t2p_l852_424eb2d74c_3._value if not local_t2p_l852_424eb2d74c_3._state else local_t2p_l852_424eb2d74c_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236, unit_27d69b177c91
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236 = True
    try:
        value_5 = local_t2p_l850_0b696ecda2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l852_424eb2d74c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l849_f06c4e3c00_0
        value_10 = _Cell(value_9)
        value_11 = unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, local_t2p_l941_c4eb588b19_2, local_t2p_l942_ac09700e8a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231"
    if not _by_value:
        local_t2p_l939_cbe7f05893_0 = local_t2p_l939_cbe7f05893_0._value if not local_t2p_l939_cbe7f05893_0._state else local_t2p_l939_cbe7f05893_0.get()
        local_t2p_l940_d44095e315_1 = local_t2p_l940_d44095e315_1._value if not local_t2p_l940_d44095e315_1._state else local_t2p_l940_d44095e315_1.get()
        local_t2p_l942_ac09700e8a_3 = local_t2p_l942_ac09700e8a_3._value if not local_t2p_l942_ac09700e8a_3._state else local_t2p_l942_ac09700e8a_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, unit_51fda80c043a, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231 = True
    try:
        value_5 = local_t2p_l940_d44095e315_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l942_ac09700e8a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l939_cbe7f05893_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l942_ac09700e8a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395(state, local_t2p_l1011_0b8148a55f_0, local_t2p_l1012_d9641f60b9_1, local_t2p_l1013_78f7c393d1_2, local_t2p_l1014_c613cca9a6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395"
    if not _by_value:
        local_t2p_l1011_0b8148a55f_0 = local_t2p_l1011_0b8148a55f_0._value if not local_t2p_l1011_0b8148a55f_0._state else local_t2p_l1011_0b8148a55f_0.get()
        local_t2p_l1012_d9641f60b9_1 = local_t2p_l1012_d9641f60b9_1._value if not local_t2p_l1012_d9641f60b9_1._state else local_t2p_l1012_d9641f60b9_1.get()
        local_t2p_l1014_c613cca9a6_3 = local_t2p_l1014_c613cca9a6_3._value if not local_t2p_l1014_c613cca9a6_3._state else local_t2p_l1014_c613cca9a6_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395 = True
    try:
        value_5 = local_t2p_l1012_d9641f60b9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1014_c613cca9a6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1011_0b8148a55f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1014_c613cca9a6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1014_c613cca9a6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_77ff974cddf37ce0f2_7329610627(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_1, local_t2p_l1017_9476119c8e_2, local_t2p_l1018_14cb2ba68c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d"
    if not _by_value:
        local_t2p_l1015_0e45ce844a_0 = local_t2p_l1015_0e45ce844a_0._value if not local_t2p_l1015_0e45ce844a_0._state else local_t2p_l1015_0e45ce844a_0.get()
        local_t2p_l1016_c31e294762_1 = local_t2p_l1016_c31e294762_1._value if not local_t2p_l1016_c31e294762_1._state else local_t2p_l1016_c31e294762_1.get()
        local_t2p_l1018_14cb2ba68c_3 = local_t2p_l1018_14cb2ba68c_3._value if not local_t2p_l1018_14cb2ba68c_3._state else local_t2p_l1018_14cb2ba68c_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, unit_51fda80c043a, unit_e3b8b841a18a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d = True
    try:
        value_5 = local_t2p_l1016_c31e294762_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1018_14cb2ba68c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1015_0e45ce844a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1018_14cb2ba68c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_2bede8a15a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7(state, local_t2p_l1206_497353d60a_0, local_t2p_l1207_58134b0d4f_1, local_t2p_l1208_bb5100fe78_2, local_t2p_l1209_2e2e786e38_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7"
    if not _by_value:
        local_t2p_l1206_497353d60a_0 = local_t2p_l1206_497353d60a_0._value if not local_t2p_l1206_497353d60a_0._state else local_t2p_l1206_497353d60a_0.get()
        local_t2p_l1207_58134b0d4f_1 = local_t2p_l1207_58134b0d4f_1._value if not local_t2p_l1207_58134b0d4f_1._state else local_t2p_l1207_58134b0d4f_1.get()
        local_t2p_l1209_2e2e786e38_3 = local_t2p_l1209_2e2e786e38_3._value if not local_t2p_l1209_2e2e786e38_3._state else local_t2p_l1209_2e2e786e38_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7 = True
    try:
        value_5 = local_t2p_l1207_58134b0d4f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1209_2e2e786e38_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1206_497353d60a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1209_2e2e786e38_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1209_2e2e786e38_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_8d97c9990e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829(state, local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1, local_t2p_l1294_54ab7f0ac5_2, local_t2p_l1295_bfe53dcffb_3, local_t2p_l1296_9c730cf0af_4, local_t2p_l1297_92a6578337_5, local_t2p_l1298_908198bfe8_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829"
    if not _by_value:
        local_t2p_l1293_d1227a5353_1 = local_t2p_l1293_d1227a5353_1._value if not local_t2p_l1293_d1227a5353_1._state else local_t2p_l1293_d1227a5353_1.get()
        local_t2p_l1294_54ab7f0ac5_2 = local_t2p_l1294_54ab7f0ac5_2._value if not local_t2p_l1294_54ab7f0ac5_2._state else local_t2p_l1294_54ab7f0ac5_2.get()
        local_t2p_l1298_908198bfe8_6 = local_t2p_l1298_908198bfe8_6._value if not local_t2p_l1298_908198bfe8_6._state else local_t2p_l1298_908198bfe8_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829 = True
    try:
        value_8 = local_t2p_l1294_54ab7f0ac5_2
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1298_908198bfe8_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1293_d1227a5353_1
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_12, value_15], 2)
        local_t2p_l1299_edf5fcfe9a_16 = _Cell(value_16)
        value_18 = local_t2p_l1299_edf5fcfe9a_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_19, "applyPatchesImpl", True, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7(state, local_t2p_l1307_19d812566a_0, local_t2p_l1308_189a6aafe6_1, local_t2p_l1309_270e541cf8_2, local_t2p_l1310_3613d8cd44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7"
    if not _by_value:
        local_t2p_l1307_19d812566a_0 = local_t2p_l1307_19d812566a_0._value if not local_t2p_l1307_19d812566a_0._state else local_t2p_l1307_19d812566a_0.get()
        local_t2p_l1308_189a6aafe6_1 = local_t2p_l1308_189a6aafe6_1._value if not local_t2p_l1308_189a6aafe6_1._state else local_t2p_l1308_189a6aafe6_1.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f240a93cc29d, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l1311_97e8d11cca_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "applyPatchesImpl", False, True)
        local_t2p_l1312_27ee713011_7 = value_7
        value_9 = local_t2p_l1311_97e8d11cca_5
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = local_t2p_l1310_3613d8cd44_3._value if not local_t2p_l1310_3613d8cd44_3._state else local_t2p_l1310_3613d8cd44_3.get()
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "length", True)
        value_14 = 1.0
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_13, value_15, True)
        local_t2p_l1313_2e9ecc8816_16 = value_16
        value_18 = local_t2p_l1311_97e8d11cca_5
        value_19 = local_t2p_l1313_2e9ecc8816_16
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_18, value_19, True)
        value_21 = local_t2p_l1313_2e9ecc8816_16
        value_22 = value_21
        value_23 = value_22
        while True:
            value_24 = local_t2p_l1311_97e8d11cca_5
            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
            value_26 = 0.0
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_25, value_27, "Ge", True)
            value_29 = value_28
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
            value_32 = value_31
            if not value_32:
                break
            try:
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "patch", False, True)
                local_t2p_l1314_037bf3f312_33 = value_33
                value_35 = local_t2p_l1314_037bf3f312_33
                value_36 = local_t2p_l1310_3613d8cd44_3._value if not local_t2p_l1310_3613d8cd44_3._state else local_t2p_l1310_3613d8cd44_3.get()
                value_37 = local_t2p_l1311_97e8d11cca_5
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
                value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_36, value_38, True)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_39, True)
                value_41 = local_t2p_l1314_037bf3f312_33
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "path", True)
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "length", True)
                value_45 = 0.0
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_44, value_46, True)
                value_48 = value_47
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                local_t2p_l1315_6d85839cc5_49 = value_49
                value_51 = local_t2p_l1315_6d85839cc5_49
                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
                if value_52:
                    value_54 = local_t2p_l1314_037bf3f312_33
                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "op", True)
                    value_57 = "replace"
                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                    value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_56, value_58, True)
                    value_60 = value_59
                    value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                    value_53 = value_61
                else:
                    value_62 = local_t2p_l1315_6d85839cc5_49
                    value_53 = value_62
                value_63 = value_53
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
                if value_64:
                    value_65 = local_t2p_l1314_037bf3f312_33
                    value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
                    value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "value", True)
                    local_t2p_l1316_94b83c0777_67 = value_67
                    value_69 = local_t2p_l1316_94b83c0777_67
                    local_t2p_l1309_270e541cf8_2._value = value_69
                    local_t2p_l1309_270e541cf8_2._state = 0
                    value_70 = local_t2p_l1316_94b83c0777_67
                    value_71 = value_70
                    value_72 = value_71
                    raise _Break()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_73 = local_t2p_l1311_97e8d11cca_5
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_73, "i", True)
                value_75 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_74, True)
                local_t2p_l1317_65ba9e4b78_75 = value_75
                value_77 = local_t2p_l1317_65ba9e4b78_75
                value_78 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_77, -1.0, True)
                local_t2p_l1318_7602cd944c_78 = value_78
                value_80 = local_t2p_l1311_97e8d11cca_5
                value_81 = local_t2p_l1318_7602cd944c_78
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_80, value_81, True)
                value_83 = local_t2p_l1317_65ba9e4b78_75
                value_84 = value_83
            except _Continue:
                continue
            except _Break:
                break
        value_85 = local_t2p_l1311_97e8d11cca_5
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = 1.0
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
        value_89 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_88, True)
        value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_86, value_89, "Gt", True)
        value_91 = value_90
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_92, True)
        if value_93:
            value_94 = local_t2p_l1310_3613d8cd44_3._value if not local_t2p_l1310_3613d8cd44_3._state else local_t2p_l1310_3613d8cd44_3.get()
            local_t2p_l1319_8e6c12d567_94 = value_94
            value_96 = local_t2p_l1319_8e6c12d567_94
            value_97 = "slice"
            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
            value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_96, value_98, True)
            local_t2p_l1320_0e63055124_99 = value_99
            value_101 = local_t2p_l1319_8e6c12d567_94
            value_102 = local_t2p_l1320_0e63055124_99
            value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_101, value_102, True)
            local_t2p_l1321_25514f801d_103 = value_103
            value_105 = local_t2p_l1321_25514f801d_103
            value_106 = local_t2p_l1319_8e6c12d567_94
            value_107 = local_t2p_l1320_0e63055124_99
            value_108 = local_t2p_l1311_97e8d11cca_5
            value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
            value_110 = 1.0
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_110,))
            value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_109, value_111, True)
            value_113 = _Cell(value_112)
            value_114 = _Vector([value_113], 1)
            local_t2p_l1322_756a391089_114 = _Cell(value_114)
            value_116 = local_t2p_l1322_756a391089_114
            value_117 = value_116
            value_118 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_105, value_106, value_107, value_117, True)
            value_119 = value_118
            local_t2p_l1323_d093f98300_119 = value_119
            value_121 = local_t2p_l1323_d093f98300_119
            local_t2p_l1310_3613d8cd44_3._value = value_121
            local_t2p_l1310_3613d8cd44_3._state = 0
            value_122 = local_t2p_l1323_d093f98300_119
            value_123 = value_122
            value_124 = value_123
        else:
            pass
        value_125 = local_t2p_l1312_27ee713011_7
        def value_126():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_126()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
        value_127 = value_126()
        value_128 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651", "getPlugin", 1.0, "", True, True, value_127, True)
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_130 = "Patches"
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
        value_132 = _Cell(value_131)
        value_133 = _Vector([value_132], 1)
        local_t2p_l1324_4e4b2a8f03_133 = _Cell(value_133)
        value_135 = local_t2p_l1324_4e4b2a8f03_133
        value_136 = value_135
        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_128, value_129, value_136, "getPlugin", True, True)
        value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "applyPatches_", True)
        value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_125, value_138, True)
        def value_140():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_140()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
        value_141 = value_140()
        value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292", "isDraft", 1.0, "", True, True, value_141, True)
        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_144 = local_t2p_l1309_270e541cf8_2._value if not local_t2p_l1309_270e541cf8_2._state else local_t2p_l1309_270e541cf8_2.get()
        value_145 = _Cell(value_144)
        value_146 = _Vector([value_145], 1)
        local_t2p_l1325_1b71715160_146 = _Cell(value_146)
        value_148 = local_t2p_l1325_1b71715160_146
        value_149 = value_148
        value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_142, value_143, value_149, "isDraft", True, True)
        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_150, True)
        if value_151:
            value_152 = local_t2p_l1312_27ee713011_7
            value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152, True)
            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_155 = local_t2p_l1309_270e541cf8_2._value if not local_t2p_l1309_270e541cf8_2._state else local_t2p_l1309_270e541cf8_2.get()
            value_156 = _Cell(value_155)
            value_157 = local_t2p_l1310_3613d8cd44_3._value if not local_t2p_l1310_3613d8cd44_3._state else local_t2p_l1310_3613d8cd44_3.get()
            value_158 = _Cell(value_157)
            value_159 = _Vector([value_156, value_158], 2)
            local_t2p_l1326_d8536add1b_159 = _Cell(value_159)
            value_161 = local_t2p_l1326_d8536add1b_159
            value_162 = value_161
            value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_153, value_154, value_162, "applyPatchesImpl", True, True)
            return value_163
        else:
            pass
        value_164 = local_t2p_l1308_189a6aafe6_1
        local_t2p_l1327_535037eea0_164 = value_164
        value_166 = local_t2p_l1327_535037eea0_164
        value_167 = "produce"
        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
        value_169 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_166, value_168, True)
        local_t2p_l1328_df27689e03_169 = value_169
        value_171 = local_t2p_l1327_535037eea0_164
        value_172 = local_t2p_l1328_df27689e03_169
        value_173 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_171, value_172, True)
        local_t2p_l1329_27b9b079a7_173 = value_173
        value_175 = local_t2p_l1329_27b9b079a7_173
        value_176 = local_t2p_l1327_535037eea0_164
        value_177 = local_t2p_l1328_df27689e03_169
        value_178 = local_t2p_l1309_270e541cf8_2._value if not local_t2p_l1309_270e541cf8_2._state else local_t2p_l1309_270e541cf8_2.get()
        value_179 = _Cell(value_178)
        value_180 = local_t2p_l1307_19d812566a_0
        value_181 = _Cell(value_180)
        value_182 = local_t2p_l1310_3613d8cd44_3
        value_183 = _Cell(value_182)
        value_184 = local_t2p_l1312_27ee713011_7
        value_185 = _Cell(value_184)
        def value_186(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_187 = capture0._value if not capture0._state else capture0.get()
                value_188 = _Cell(value_187)
                value_189 = capture1._value if not capture1._state else capture1.get()
                value_190 = _Cell(value_189)
                value_191 = capture2._value if not capture2._state else capture2.get()
                value_192 = _Cell(value_191)
                return value_186(value_188, value_190, value_192)
            return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a), (state, capture0, capture1, capture2,))
        value_193 = value_186(value_181, value_183, value_185)
        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_193, True)
        value_195 = _Cell(value_194)
        value_196 = _Vector([value_179, value_195], 2)
        local_t2p_l1330_c9453930cf_196 = _Cell(value_196)
        value_198 = local_t2p_l1330_c9453930cf_196
        value_199 = value_198
        value_200 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_175, value_176, value_177, value_199, True)
        value_201 = value_200
        return value_201
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_202
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a(state, local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1594_3dcc330c67_4, local_t2p_l1595_1da9b876fe_5, local_t2p_l1596_c4e2ed7e59_6, local_t2p_l1597_81ec187a82_7, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9, local_t2p_l1600_5e2900c696_10, local_t2p_l1601_90253dd017_11, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a"
    if not _by_value:
        local_t2p_l1590_bf43ab69f7_0 = local_t2p_l1590_bf43ab69f7_0._value if not local_t2p_l1590_bf43ab69f7_0._state else local_t2p_l1590_bf43ab69f7_0.get()
        local_t2p_l1591_6a01b3a610_1 = local_t2p_l1591_6a01b3a610_1._value if not local_t2p_l1591_6a01b3a610_1._state else local_t2p_l1591_6a01b3a610_1.get()
        local_t2p_l1592_e56ce52d78_2 = local_t2p_l1592_e56ce52d78_2._value if not local_t2p_l1592_e56ce52d78_2._state else local_t2p_l1592_e56ce52d78_2.get()
        local_t2p_l1593_28a1848bf9_3 = local_t2p_l1593_28a1848bf9_3._value if not local_t2p_l1593_28a1848bf9_3._state else local_t2p_l1593_28a1848bf9_3.get()
        local_t2p_l1598_3960fbc2a8_8 = local_t2p_l1598_3960fbc2a8_8._value if not local_t2p_l1598_3960fbc2a8_8._state else local_t2p_l1598_3960fbc2a8_8.get()
        local_t2p_l1599_184872641d_9 = local_t2p_l1599_184872641d_9._value if not local_t2p_l1599_184872641d_9._state else local_t2p_l1599_184872641d_9.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a = True
    try:
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "base_", True, True)
        local_t2p_l1602_96c3d7e989_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "assigned_", True, True)
        local_t2p_l1603_f1dcd035a8_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "copy_", True, True)
        local_t2p_l1604_f70011fe1b_17 = value_17
        value_19 = local_t2p_l1598_3960fbc2a8_8
        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_19, True)
        local_t2p_l1605_60750d9a57_20 = value_20
        value_22 = local_t2p_l1602_96c3d7e989_13
        value_23 = local_t2p_l1605_60750d9a57_20
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "base_", True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24, True)
        value_26 = local_t2p_l1603_f1dcd035a8_15
        value_27 = local_t2p_l1605_60750d9a57_20
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "assigned_", True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_28, True)
        value_30 = local_t2p_l1604_f70011fe1b_17
        value_31 = local_t2p_l1598_3960fbc2a8_8
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "copy_", True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_32, True)
        value_34 = local_t2p_l1604_f70011fe1b_17
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "length", True)
        value_37 = local_t2p_l1602_96c3d7e989_13
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "length", True)
        value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_36, value_39, "Lt", True)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        if value_43:
            value_44 = local_t2p_l1604_f70011fe1b_17
            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
            value_46 = _Cell(value_45)
            value_47 = local_t2p_l1602_96c3d7e989_13
            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
            value_49 = _Cell(value_48)
            value_50 = _Vector([value_46, value_49], 2)
            local_t2p_l1606_9baef8b129_50 = _Cell(value_50)
            value_52 = local_t2p_l1606_9baef8b129_50
            value_53 = value_52
            value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_53, True)
            local_t2p_l1607_c66fa577de_54 = value_54
            value_56 = local_t2p_l1607_c66fa577de_54
            value_57 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_56, True)
            local_t2p_l1608_e83a8139ff_57 = value_57
            local_t2p_l1609_1393d963e2_58 = _Cell(None, False)
            value_60 = None
            try:
                try:
                    def value_62():
                        nonlocal local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9
                        value_63 = local_t2p_l1602_96c3d7e989_13
                        value_64 = local_t2p_l1608_e83a8139ff_57
                        value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_64, 0.0, True)
                        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_63, value_65, True)
                        value_67 = local_t2p_l1604_f70011fe1b_17
                        value_68 = local_t2p_l1608_e83a8139ff_57
                        value_69 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_68, 1.0, True)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_67, value_69, True)
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_72 = value_71
                        local_t2p_l1609_1393d963e2_58._value = value_72
                        local_t2p_l1609_1393d963e2_58._state = 0
                    value_62()
                except _Thrown as value_61:
                    if value_61.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1610_c5bb484954_72 = _Cell(value_61.value)
                        value_74 = None
                        try:
                            try:
                                def value_76():
                                    nonlocal local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9
                                    value_77 = None
                                    try:
                                        try:
                                            value_79 = local_t2p_l1608_e83a8139ff_57
                                            value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_79, True)
                                        except _Thrown as value_78:
                                            if value_78.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l1611_a7bad2e2da_80 = _Cell(value_78.value)
                                            else:
                                                raise
                                    except BaseException as value_78:
                                        value_77 = value_78
                                    if not isinstance(value_77, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_77):
                                                pass
                                        except BaseException as value_78:
                                            value_77 = value_78
                                    if value_77 is not None:
                                        raise value_77
                                value_76()
                            except _Thrown as value_75:
                                if value_75.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1612_1332455529_81 = _Cell(value_75.value)
                                else:
                                    raise
                        except BaseException as value_75:
                            value_74 = value_75
                        if not isinstance(value_74, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_74):
                                    pass
                            except BaseException as value_75:
                                value_74 = value_75
                        if value_74 is not None:
                            raise value_74
                        value_83 = local_t2p_l1610_c5bb484954_72._value if not local_t2p_l1610_c5bb484954_72._state else local_t2p_l1610_c5bb484954_72.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_83, True)
                    else:
                        raise
            except BaseException as value_61:
                value_60 = value_61
            if not isinstance(value_60, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_60):
                        pass
                except BaseException as value_61:
                    value_60 = value_61
            if value_60 is not None:
                raise value_60
            value_84 = local_t2p_l1609_1393d963e2_58._value if not local_t2p_l1609_1393d963e2_58._state else local_t2p_l1609_1393d963e2_58.get()
            value_85 = value_84
            value_86 = local_t2p_l1608_e83a8139ff_57
            value_87 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_86, 2.0, True)
            value_88 = local_t2p_l1607_c66fa577de_54
            value_89 = value_88
            value_90 = local_t2p_l1601_90253dd017_11._value if not local_t2p_l1601_90253dd017_11._state else local_t2p_l1601_90253dd017_11.get()
            value_91 = _Cell(value_90)
            value_92 = local_t2p_l1600_5e2900c696_10._value if not local_t2p_l1600_5e2900c696_10._state else local_t2p_l1600_5e2900c696_10.get()
            value_93 = _Cell(value_92)
            value_94 = _Vector([value_91, value_93], 2)
            local_t2p_l1613_74a1aac59d_94 = _Cell(value_94)
            value_96 = local_t2p_l1613_74a1aac59d_94
            value_97 = value_96
            value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_97, True)
            local_t2p_l1614_dc3e676bc8_98 = value_98
            value_100 = local_t2p_l1614_dc3e676bc8_98
            value_101 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_100, True)
            local_t2p_l1615_5019fb7d16_101 = value_101
            local_t2p_l1616_53e1bde191_102 = _Cell(None, False)
            value_104 = None
            try:
                try:
                    def value_106():
                        nonlocal local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9
                        value_107 = local_t2p_l1615_5019fb7d16_101
                        value_108 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_107, 0.0, True)
                        local_t2p_l1600_5e2900c696_10._value = value_108
                        local_t2p_l1600_5e2900c696_10._state = 0
                        value_109 = local_t2p_l1615_5019fb7d16_101
                        value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_109, 1.0, True)
                        local_t2p_l1601_90253dd017_11._value = value_110
                        local_t2p_l1601_90253dd017_11._state = 0
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_112 = value_111
                        local_t2p_l1616_53e1bde191_102._value = value_112
                        local_t2p_l1616_53e1bde191_102._state = 0
                    value_106()
                except _Thrown as value_105:
                    if value_105.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1617_f1611a09e7_112 = _Cell(value_105.value)
                        value_114 = None
                        try:
                            try:
                                def value_116():
                                    nonlocal local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9
                                    value_117 = None
                                    try:
                                        try:
                                            value_119 = local_t2p_l1615_5019fb7d16_101
                                            value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_119, True)
                                        except _Thrown as value_118:
                                            if value_118.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l1618_0b7ee226e5_120 = _Cell(value_118.value)
                                            else:
                                                raise
                                    except BaseException as value_118:
                                        value_117 = value_118
                                    if not isinstance(value_117, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_117):
                                                pass
                                        except BaseException as value_118:
                                            value_117 = value_118
                                    if value_117 is not None:
                                        raise value_117
                                value_116()
                            except _Thrown as value_115:
                                if value_115.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1619_815cffc3c1_121 = _Cell(value_115.value)
                                else:
                                    raise
                        except BaseException as value_115:
                            value_114 = value_115
                        if not isinstance(value_114, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_114):
                                    pass
                            except BaseException as value_115:
                                value_114 = value_115
                        if value_114 is not None:
                            raise value_114
                        value_123 = local_t2p_l1617_f1611a09e7_112._value if not local_t2p_l1617_f1611a09e7_112._state else local_t2p_l1617_f1611a09e7_112.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_123, True)
                    else:
                        raise
            except BaseException as value_105:
                value_104 = value_105
            if not isinstance(value_104, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_104):
                        pass
                except BaseException as value_105:
                    value_104 = value_105
            if value_104 is not None:
                raise value_104
            value_124 = local_t2p_l1616_53e1bde191_102._value if not local_t2p_l1616_53e1bde191_102._state else local_t2p_l1616_53e1bde191_102.get()
            value_125 = value_124
            value_126 = local_t2p_l1615_5019fb7d16_101
            value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_126, 2.0, True)
            value_128 = local_t2p_l1614_dc3e676bc8_98
            value_129 = value_128
        else:
            pass
        value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l1620_77574b5ffb_130 = _Cell(value_130)
        value_132 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
        value_133 = 0.0
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_133,))
        value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_134, True)
        value_136 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
        value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_136, True)
        local_t2p_l1620_77574b5ffb_130._value = value_137
        local_t2p_l1620_77574b5ffb_130._state = 0
        while True:
            value_138 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
            value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
            value_140 = local_t2p_l1602_96c3d7e989_13
            value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
            value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_141, "length", True)
            value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_139, value_142, "Lt", True)
            value_144 = value_143
            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
            value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_145, True)
            value_147 = value_146
            if not value_147:
                break
            try:
                value_148 = local_t2p_l1603_f1dcd035a8_15
                value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148, True)
                value_150 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
                value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
                value_152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_149, value_151, True)
                local_t2p_l1621_5eca5aa561_152 = value_152
                value_154 = local_t2p_l1621_5eca5aa561_152
                value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_154, True)
                if value_155:
                    value_157 = local_t2p_l1604_f70011fe1b_17
                    value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
                    value_159 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
                    value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
                    value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_158, value_160, True)
                    value_162 = local_t2p_l1602_96c3d7e989_13
                    value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162, True)
                    value_164 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
                    value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
                    value_166 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_163, value_165, True)
                    value_167 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_161, value_166, True)
                    value_168 = not (value_167)
                    value_169 = value_168
                    value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_169,))
                    value_156 = value_170
                else:
                    value_171 = local_t2p_l1621_5eca5aa561_152
                    value_156 = value_171
                value_172 = value_156
                value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_172, True)
                if value_173:
                    def value_174():
                        nonlocal local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9
                        value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "path", False, True)
                        local_t2p_l1622_fa4d1e5576_175 = value_175
                        value_177 = local_t2p_l1622_fa4d1e5576_175
                        value_178 = local_t2p_l1599_184872641d_9
                        local_t2p_l1623_8aa01d5e3c_178 = value_178
                        value_180 = local_t2p_l1623_8aa01d5e3c_178
                        value_181 = "concat"
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                        value_183 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_180, value_182, True)
                        local_t2p_l1624_6b6b94acf3_183 = value_183
                        value_185 = local_t2p_l1623_8aa01d5e3c_178
                        value_186 = local_t2p_l1624_6b6b94acf3_183
                        value_187 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_185, value_186, True)
                        local_t2p_l1625_475a7b3033_187 = value_187
                        value_189 = local_t2p_l1625_475a7b3033_187
                        value_190 = local_t2p_l1623_8aa01d5e3c_178
                        value_191 = local_t2p_l1624_6b6b94acf3_183
                        value_192 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
                        value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192, True)
                        value_194 = _Cell(value_193)
                        value_195 = _Vector([value_194], 1)
                        local_t2p_l1626_4b7331ba58_195 = _Cell(value_195)
                        value_197 = local_t2p_l1626_4b7331ba58_195
                        value_198 = value_197
                        value_199 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_198, True)
                        value_200 = _Cell(value_199)
                        value_201 = _Vector([value_200], 1)
                        local_t2p_l1627_840b758a66_201 = _Cell(value_201)
                        value_203 = local_t2p_l1627_840b758a66_201
                        value_204 = value_203
                        value_205 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_189, value_190, value_191, value_204, True)
                        value_206 = value_205
                        value_207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_177, value_206, True)
                        value_208 = local_t2p_l1600_5e2900c696_10._value if not local_t2p_l1600_5e2900c696_10._state else local_t2p_l1600_5e2900c696_10.get()
                        local_t2p_l1628_92e2eb1007_208 = value_208
                        value_210 = local_t2p_l1628_92e2eb1007_208
                        value_211 = "push"
                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                        value_213 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_210, value_212, True)
                        local_t2p_l1629_225115dc4e_213 = value_213
                        value_215 = local_t2p_l1628_92e2eb1007_208
                        value_216 = local_t2p_l1629_225115dc4e_213
                        value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_215, value_216, True)
                        local_t2p_l1630_53c0918757_217 = value_217
                        value_219 = local_t2p_l1630_53c0918757_217
                        value_220 = local_t2p_l1628_92e2eb1007_208
                        value_221 = local_t2p_l1629_225115dc4e_213
                        value_222 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l1631_2c12d76c13_222 = value_222
                        value_224 = local_t2p_l1631_2c12d76c13_222
                        value_225 = local_t2p_l1590_bf43ab69f7_0
                        value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225, True)
                        value_227 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_224, "op", value_226, True)
                        value_228 = local_t2p_l1631_2c12d76c13_222
                        value_229 = local_t2p_l1622_fa4d1e5576_175
                        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
                        value_231 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_228, "path", value_230, True)
                        value_232 = local_t2p_l1631_2c12d76c13_222
                        value_233 = local_t2p_l1593_28a1848bf9_3
                        value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_233, True)
                        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_236 = local_t2p_l1604_f70011fe1b_17
                        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
                        value_238 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
                        value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_238, True)
                        value_240 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_237, value_239, True)
                        value_241 = _Cell(value_240)
                        value_242 = _Vector([value_241], 1)
                        local_t2p_l1632_02766829db_242 = _Cell(value_242)
                        value_244 = local_t2p_l1632_02766829db_242
                        value_245 = value_244
                        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_234, value_235, value_245, "clonePatchValueIfNeeded", True, True)
                        value_247 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_232, "value", value_246, True)
                        value_248 = local_t2p_l1631_2c12d76c13_222
                        value_249 = value_248
                        value_250 = _Cell(value_249)
                        value_251 = _Vector([value_250], 1)
                        local_t2p_l1633_6d1d37446e_251 = _Cell(value_251)
                        value_253 = local_t2p_l1633_6d1d37446e_251
                        value_254 = value_253
                        value_255 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_219, value_220, value_221, value_254, True)
                        value_256 = value_255
                        value_257 = local_t2p_l1601_90253dd017_11._value if not local_t2p_l1601_90253dd017_11._state else local_t2p_l1601_90253dd017_11.get()
                        local_t2p_l1634_7cf79ce4ca_257 = value_257
                        value_259 = local_t2p_l1634_7cf79ce4ca_257
                        value_260 = "push"
                        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
                        value_262 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_259, value_261, True)
                        local_t2p_l1635_2082b84d04_262 = value_262
                        value_264 = local_t2p_l1634_7cf79ce4ca_257
                        value_265 = local_t2p_l1635_2082b84d04_262
                        value_266 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_264, value_265, True)
                        local_t2p_l1636_4c9d6a5726_266 = value_266
                        value_268 = local_t2p_l1636_4c9d6a5726_266
                        value_269 = local_t2p_l1634_7cf79ce4ca_257
                        value_270 = local_t2p_l1635_2082b84d04_262
                        value_271 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l1637_e0c92e45a2_271 = value_271
                        value_273 = local_t2p_l1637_e0c92e45a2_271
                        value_274 = local_t2p_l1590_bf43ab69f7_0
                        value_275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_274, True)
                        value_276 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_273, "op", value_275, True)
                        value_277 = local_t2p_l1637_e0c92e45a2_271
                        value_278 = local_t2p_l1622_fa4d1e5576_175
                        value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_278, True)
                        value_280 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_277, "path", value_279, True)
                        value_281 = local_t2p_l1637_e0c92e45a2_271
                        value_282 = local_t2p_l1593_28a1848bf9_3
                        value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282, True)
                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_285 = local_t2p_l1602_96c3d7e989_13
                        value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285, True)
                        value_287 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
                        value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287, True)
                        value_289 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_286, value_288, True)
                        value_290 = _Cell(value_289)
                        value_291 = _Vector([value_290], 1)
                        local_t2p_l1638_d4f7f28a68_291 = _Cell(value_291)
                        value_293 = local_t2p_l1638_d4f7f28a68_291
                        value_294 = value_293
                        value_295 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_283, value_284, value_294, "clonePatchValueIfNeeded", True, True)
                        value_296 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_281, "value", value_295, True)
                        value_297 = local_t2p_l1637_e0c92e45a2_271
                        value_298 = value_297
                        value_299 = _Cell(value_298)
                        value_300 = _Vector([value_299], 1)
                        local_t2p_l1639_87f990c5d2_300 = _Cell(value_300)
                        value_302 = local_t2p_l1639_87f990c5d2_300
                        value_303 = value_302
                        value_304 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_268, value_269, value_270, value_303, True)
                        value_305 = value_304
                    value_174()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_306 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
                value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_306, True)
                local_t2p_l1620_77574b5ffb_130._value = value_307
                local_t2p_l1620_77574b5ffb_130._state = 0
                value_308 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
                value_309 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_308, "i", True)
                value_310 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_309, True)
                local_t2p_l1640_8725a5edfe_310 = value_310
                value_312 = local_t2p_l1640_8725a5edfe_310
                value_313 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_312, 1.0, True)
                local_t2p_l1641_809b853bb8_313 = value_313
                value_315 = local_t2p_l1620_77574b5ffb_130._value if not local_t2p_l1620_77574b5ffb_130._state else local_t2p_l1620_77574b5ffb_130.get()
                value_316 = local_t2p_l1641_809b853bb8_313
                value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_315, value_316, True)
                value_318 = local_t2p_l1640_8725a5edfe_310
                value_319 = value_318
            except _Continue:
                continue
            except _Break:
                break
        value_320 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l1642_fac0e2f49c_320 = _Cell(value_320)
        value_322 = local_t2p_l1642_fac0e2f49c_320._value if not local_t2p_l1642_fac0e2f49c_320._state else local_t2p_l1642_fac0e2f49c_320.get()
        value_323 = local_t2p_l1602_96c3d7e989_13
        value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323, True)
        value_325 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_324, "length", True)
        value_326 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_322, value_325, True)
        value_327 = local_t2p_l1642_fac0e2f49c_320._value if not local_t2p_l1642_fac0e2f49c_320._state else local_t2p_l1642_fac0e2f49c_320.get()
        value_328 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_327, True)
        local_t2p_l1642_fac0e2f49c_320._value = value_328
        local_t2p_l1642_fac0e2f49c_320._state = 0
        while True:
            value_329 = local_t2p_l1642_fac0e2f49c_320._value if not local_t2p_l1642_fac0e2f49c_320._state else local_t2p_l1642_fac0e2f49c_320.get()
            value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329, True)
            value_331 = local_t2p_l1604_f70011fe1b_17
            value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331, True)
            value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_332, "length", True)
            value_334 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_330, value_333, "Lt", True)
            value_335 = value_334
            value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_335,))
            value_337 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_336, True)
            value_338 = value_337
            if not value_338:
                break
            try:
                value_339 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "path", False, True)
                local_t2p_l1643_d4ad2a95d2_339 = value_339
                value_341 = local_t2p_l1643_d4ad2a95d2_339
                def value_342():
                    nonlocal local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9
                    value_343 = local_t2p_l1599_184872641d_9
                    local_t2p_l1644_911c238d9f_343 = value_343
                    value_345 = local_t2p_l1644_911c238d9f_343
                    value_346 = "concat"
                    value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_346,))
                    value_348 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_345, value_347, True)
                    local_t2p_l1645_351ce8d156_348 = value_348
                    value_350 = local_t2p_l1644_911c238d9f_343
                    value_351 = local_t2p_l1645_351ce8d156_348
                    value_352 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_350, value_351, True)
                    local_t2p_l1646_078e8ba391_352 = value_352
                    value_354 = local_t2p_l1646_078e8ba391_352
                    value_355 = local_t2p_l1644_911c238d9f_343
                    value_356 = local_t2p_l1645_351ce8d156_348
                    value_357 = local_t2p_l1642_fac0e2f49c_320._value if not local_t2p_l1642_fac0e2f49c_320._state else local_t2p_l1642_fac0e2f49c_320.get()
                    value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357, True)
                    value_359 = _Cell(value_358)
                    value_360 = _Vector([value_359], 1)
                    local_t2p_l1647_caa9f391ae_360 = _Cell(value_360)
                    value_362 = local_t2p_l1647_caa9f391ae_360
                    value_363 = value_362
                    value_364 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_363, True)
                    value_365 = _Cell(value_364)
                    value_366 = _Vector([value_365], 1)
                    local_t2p_l1648_8c5590b543_366 = _Cell(value_366)
                    value_368 = local_t2p_l1648_8c5590b543_366
                    value_369 = value_368
                    value_370 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_354, value_355, value_356, value_369, True)
                    value_371 = value_370
                    return value_371
                value_372 = value_342()
                value_373 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_341, value_372, True)
                def value_374():
                    nonlocal local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9
                    value_375 = local_t2p_l1600_5e2900c696_10._value if not local_t2p_l1600_5e2900c696_10._state else local_t2p_l1600_5e2900c696_10.get()
                    local_t2p_l1649_35b3f8847f_375 = value_375
                    value_377 = local_t2p_l1649_35b3f8847f_375
                    value_378 = "push"
                    value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_378,))
                    value_380 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_377, value_379, True)
                    local_t2p_l1650_2056037574_380 = value_380
                    value_382 = local_t2p_l1649_35b3f8847f_375
                    value_383 = local_t2p_l1650_2056037574_380
                    value_384 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_382, value_383, True)
                    local_t2p_l1651_c6cff4643a_384 = value_384
                    value_386 = local_t2p_l1651_c6cff4643a_384
                    value_387 = local_t2p_l1649_35b3f8847f_375
                    value_388 = local_t2p_l1650_2056037574_380
                    value_389 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l1652_9702237bc9_389 = value_389
                    value_391 = local_t2p_l1652_9702237bc9_389
                    value_392 = local_t2p_l1591_6a01b3a610_1
                    value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392, True)
                    value_394 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_391, "op", value_393, True)
                    value_395 = local_t2p_l1652_9702237bc9_389
                    value_396 = local_t2p_l1643_d4ad2a95d2_339
                    value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396, True)
                    value_398 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_395, "path", value_397, True)
                    value_399 = local_t2p_l1652_9702237bc9_389
                    value_400 = local_t2p_l1593_28a1848bf9_3
                    value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400, True)
                    value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_403 = local_t2p_l1604_f70011fe1b_17
                    value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_403, True)
                    value_405 = local_t2p_l1642_fac0e2f49c_320._value if not local_t2p_l1642_fac0e2f49c_320._state else local_t2p_l1642_fac0e2f49c_320.get()
                    value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405, True)
                    value_407 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_404, value_406, True)
                    value_408 = _Cell(value_407)
                    value_409 = _Vector([value_408], 1)
                    local_t2p_l1653_8a65f493a7_409 = _Cell(value_409)
                    value_411 = local_t2p_l1653_8a65f493a7_409
                    value_412 = value_411
                    value_413 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_401, value_402, value_412, "clonePatchValueIfNeeded", True, True)
                    value_414 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_399, "value", value_413, True)
                    value_415 = local_t2p_l1652_9702237bc9_389
                    value_416 = value_415
                    value_417 = _Cell(value_416)
                    value_418 = _Vector([value_417], 1)
                    local_t2p_l1654_2f434f69d8_418 = _Cell(value_418)
                    value_420 = local_t2p_l1654_2f434f69d8_418
                    value_421 = value_420
                    value_422 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_386, value_387, value_388, value_421, True)
                    value_423 = value_422
                    return value_423
                value_424 = value_374()
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_425 = local_t2p_l1642_fac0e2f49c_320._value if not local_t2p_l1642_fac0e2f49c_320._state else local_t2p_l1642_fac0e2f49c_320.get()
                value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_425, True)
                local_t2p_l1642_fac0e2f49c_320._value = value_426
                local_t2p_l1642_fac0e2f49c_320._state = 0
                value_427 = local_t2p_l1642_fac0e2f49c_320._value if not local_t2p_l1642_fac0e2f49c_320._state else local_t2p_l1642_fac0e2f49c_320.get()
                value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_427, "i", True)
                value_429 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_428, True)
                local_t2p_l1655_2e621b3027_429 = value_429
                value_431 = local_t2p_l1655_2e621b3027_429
                value_432 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_431, 1.0, True)
                local_t2p_l1656_22616d5f26_432 = value_432
                value_434 = local_t2p_l1642_fac0e2f49c_320._value if not local_t2p_l1642_fac0e2f49c_320._state else local_t2p_l1642_fac0e2f49c_320.get()
                value_435 = local_t2p_l1656_22616d5f26_432
                value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_434, value_435, True)
                value_437 = local_t2p_l1655_2e621b3027_429
                value_438 = value_437
            except _Continue:
                continue
            except _Break:
                break
        value_439 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l1657_176301b59b_439 = _Cell(value_439)
        value_441 = local_t2p_l1657_176301b59b_439._value if not local_t2p_l1657_176301b59b_439._state else local_t2p_l1657_176301b59b_439.get()
        value_442 = local_t2p_l1604_f70011fe1b_17
        value_443 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_442, True)
        value_444 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_443, "length", True)
        value_445 = 1.0
        value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_445,))
        value_447 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_444, value_446, True)
        value_448 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_441, value_447, True)
        value_449 = local_t2p_l1657_176301b59b_439._value if not local_t2p_l1657_176301b59b_439._state else local_t2p_l1657_176301b59b_439.get()
        value_450 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_449, True)
        local_t2p_l1657_176301b59b_439._value = value_450
        local_t2p_l1657_176301b59b_439._state = 0
        while True:
            value_451 = local_t2p_l1602_96c3d7e989_13
            value_452 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_451, True)
            value_453 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_452, "length", True)
            value_454 = local_t2p_l1657_176301b59b_439._value if not local_t2p_l1657_176301b59b_439._state else local_t2p_l1657_176301b59b_439.get()
            value_455 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_454, True)
            value_456 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_453, value_455, "Le", True)
            value_457 = value_456
            value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_457,))
            value_459 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_458, True)
            value_460 = value_459
            if not value_460:
                break
            try:
                value_461 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "path", False, True)
                local_t2p_l1658_8720df9d88_461 = value_461
                value_463 = local_t2p_l1658_8720df9d88_461
                def value_464():
                    nonlocal local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9
                    value_465 = local_t2p_l1599_184872641d_9
                    local_t2p_l1659_bbf23fe095_465 = value_465
                    value_467 = local_t2p_l1659_bbf23fe095_465
                    value_468 = "concat"
                    value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_468,))
                    value_470 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_467, value_469, True)
                    local_t2p_l1660_fd26f1426b_470 = value_470
                    value_472 = local_t2p_l1659_bbf23fe095_465
                    value_473 = local_t2p_l1660_fd26f1426b_470
                    value_474 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_472, value_473, True)
                    local_t2p_l1661_52dbb4c987_474 = value_474
                    value_476 = local_t2p_l1661_52dbb4c987_474
                    value_477 = local_t2p_l1659_bbf23fe095_465
                    value_478 = local_t2p_l1660_fd26f1426b_470
                    value_479 = local_t2p_l1657_176301b59b_439._value if not local_t2p_l1657_176301b59b_439._state else local_t2p_l1657_176301b59b_439.get()
                    value_480 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_479, True)
                    value_481 = _Cell(value_480)
                    value_482 = _Vector([value_481], 1)
                    local_t2p_l1662_2eeae88397_482 = _Cell(value_482)
                    value_484 = local_t2p_l1662_2eeae88397_482
                    value_485 = value_484
                    value_486 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_485, True)
                    value_487 = _Cell(value_486)
                    value_488 = _Vector([value_487], 1)
                    local_t2p_l1663_6fcafa651f_488 = _Cell(value_488)
                    value_490 = local_t2p_l1663_6fcafa651f_488
                    value_491 = value_490
                    value_492 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_476, value_477, value_478, value_491, True)
                    value_493 = value_492
                    return value_493
                value_494 = value_464()
                value_495 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_463, value_494, True)
                def value_496():
                    nonlocal local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1, local_t2p_l1592_e56ce52d78_2, local_t2p_l1593_28a1848bf9_3, local_t2p_l1598_3960fbc2a8_8, local_t2p_l1599_184872641d_9
                    value_497 = local_t2p_l1601_90253dd017_11._value if not local_t2p_l1601_90253dd017_11._state else local_t2p_l1601_90253dd017_11.get()
                    local_t2p_l1664_c9faccc141_497 = value_497
                    value_499 = local_t2p_l1664_c9faccc141_497
                    value_500 = "push"
                    value_501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_500,))
                    value_502 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_499, value_501, True)
                    local_t2p_l1665_b144d6a97b_502 = value_502
                    value_504 = local_t2p_l1664_c9faccc141_497
                    value_505 = local_t2p_l1665_b144d6a97b_502
                    value_506 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_504, value_505, True)
                    local_t2p_l1666_30135c028e_506 = value_506
                    value_508 = local_t2p_l1666_30135c028e_506
                    value_509 = local_t2p_l1664_c9faccc141_497
                    value_510 = local_t2p_l1665_b144d6a97b_502
                    value_511 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l1667_c06ade3d60_511 = value_511
                    value_513 = local_t2p_l1667_c06ade3d60_511
                    value_514 = local_t2p_l1592_e56ce52d78_2
                    value_515 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_514, True)
                    value_516 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_513, "op", value_515, True)
                    value_517 = local_t2p_l1667_c06ade3d60_511
                    value_518 = local_t2p_l1658_8720df9d88_461
                    value_519 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_518, True)
                    value_520 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_517, "path", value_519, True)
                    value_521 = local_t2p_l1667_c06ade3d60_511
                    value_522 = value_521
                    value_523 = _Cell(value_522)
                    value_524 = _Vector([value_523], 1)
                    local_t2p_l1668_37c393edcf_524 = _Cell(value_524)
                    value_526 = local_t2p_l1668_37c393edcf_524
                    value_527 = value_526
                    value_528 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_508, value_509, value_510, value_527, True)
                    value_529 = value_528
                    return value_529
                value_530 = value_496()
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_531 = local_t2p_l1657_176301b59b_439._value if not local_t2p_l1657_176301b59b_439._state else local_t2p_l1657_176301b59b_439.get()
                value_532 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_531, True)
                local_t2p_l1657_176301b59b_439._value = value_532
                local_t2p_l1657_176301b59b_439._state = 0
                value_533 = local_t2p_l1657_176301b59b_439._value if not local_t2p_l1657_176301b59b_439._state else local_t2p_l1657_176301b59b_439.get()
                value_534 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_533, "i", True)
                value_535 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_534, True)
                local_t2p_l1669_9d7e7266e5_535 = value_535
                value_537 = local_t2p_l1669_9d7e7266e5_535
                value_538 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_537, -1.0, True)
                local_t2p_l1670_d1f716a6cc_538 = value_538
                value_540 = local_t2p_l1657_176301b59b_439._value if not local_t2p_l1657_176301b59b_439._state else local_t2p_l1657_176301b59b_439.get()
                value_541 = local_t2p_l1670_d1f716a6cc_538
                value_542 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_540, value_541, True)
                value_543 = local_t2p_l1670_d1f716a6cc_538
                value_544 = value_543
            except _Continue:
                continue
            except _Break:
                break
        value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_545)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35(state, local_t2p_l1679_46fe852cfd_0, local_t2p_l1680_abe991f14e_1, local_t2p_l1681_d4ba3146b3_2, local_t2p_l1682_9317f877b3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35"
    if not _by_value:
        local_t2p_l1679_46fe852cfd_0 = local_t2p_l1679_46fe852cfd_0._value if not local_t2p_l1679_46fe852cfd_0._state else local_t2p_l1679_46fe852cfd_0.get()
        local_t2p_l1680_abe991f14e_1 = local_t2p_l1680_abe991f14e_1._value if not local_t2p_l1680_abe991f14e_1._state else local_t2p_l1680_abe991f14e_1.get()
        local_t2p_l1682_9317f877b3_3 = local_t2p_l1682_9317f877b3_3._value if not local_t2p_l1682_9317f877b3_3._state else local_t2p_l1682_9317f877b3_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35, unit_51fda80c043a, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_012a1b4c35 = True
    try:
        value_5 = local_t2p_l1680_abe991f14e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1682_9317f877b3_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1679_46fe852cfd_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1682_9317f877b3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1682_9317f877b3_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_09a2dfb0ac(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e(state, local_t2p_l1899_e0223ac5aa_0, local_t2p_l1900_6b9eb2f883_1, local_t2p_l1901_1e9e4abafe_2, local_t2p_l1902_d8903ce474_3, local_t2p_l1903_468bfb5cb5_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e"
    if not _by_value:
        local_t2p_l1899_e0223ac5aa_0 = local_t2p_l1899_e0223ac5aa_0._value if not local_t2p_l1899_e0223ac5aa_0._state else local_t2p_l1899_e0223ac5aa_0.get()
        local_t2p_l1900_6b9eb2f883_1 = local_t2p_l1900_6b9eb2f883_1._value if not local_t2p_l1900_6b9eb2f883_1._state else local_t2p_l1900_6b9eb2f883_1.get()
        local_t2p_l1901_1e9e4abafe_2 = local_t2p_l1901_1e9e4abafe_2._value if not local_t2p_l1901_1e9e4abafe_2._state else local_t2p_l1901_1e9e4abafe_2.get()
        local_t2p_l1902_d8903ce474_3 = local_t2p_l1902_d8903ce474_3._value if not local_t2p_l1902_d8903ce474_3._state else local_t2p_l1902_d8903ce474_3.get()
        local_t2p_l1903_468bfb5cb5_4 = local_t2p_l1903_468bfb5cb5_4._value if not local_t2p_l1903_468bfb5cb5_4._state else local_t2p_l1903_468bfb5cb5_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e, unit_29c5323b51b8, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_368705c42e = True
    try:
        value_6 = local_t2p_l1899_e0223ac5aa_0
        value_7 = local_t2p_l1903_468bfb5cb5_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1900_6b9eb2f883_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1901_1e9e4abafe_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1902_d8903ce474_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1903_468bfb5cb5_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1903_468bfb5cb5_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l1903_468bfb5cb5_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = local_t2p_l1903_468bfb5cb5_4
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 3.0, True)
        value_23 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695(state, local_t2p_l2245_ae922251fc_0, local_t2p_l2246_14a87b5388_1, local_t2p_l2247_5465214602_2, local_t2p_l2248_74cce6a289_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695"
    if not _by_value:
        local_t2p_l2245_ae922251fc_0 = local_t2p_l2245_ae922251fc_0._value if not local_t2p_l2245_ae922251fc_0._state else local_t2p_l2245_ae922251fc_0.get()
        local_t2p_l2246_14a87b5388_1 = local_t2p_l2246_14a87b5388_1._value if not local_t2p_l2246_14a87b5388_1._state else local_t2p_l2246_14a87b5388_1.get()
        local_t2p_l2247_5465214602_2 = local_t2p_l2247_5465214602_2._value if not local_t2p_l2247_5465214602_2._state else local_t2p_l2247_5465214602_2.get()
        local_t2p_l2248_74cce6a289_3 = local_t2p_l2248_74cce6a289_3._value if not local_t2p_l2248_74cce6a289_3._state else local_t2p_l2248_74cce6a289_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695 = True
    try:
        value_5 = local_t2p_l2248_74cce6a289_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2245_ae922251fc_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2246_14a87b5388_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2247_5465214602_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2248_74cce6a289_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_69df7afc14(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4(state, local_t2p_l2348_bc727b0b5f_0, local_t2p_l2349_f13839ddf0_1, local_t2p_l2350_da6fda5d85_2, local_t2p_l2351_6554d40a5d_3, local_t2p_l2352_17d3714f0e_4, local_t2p_l2353_543e622721_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4"
    if not _by_value:
        local_t2p_l2348_bc727b0b5f_0 = local_t2p_l2348_bc727b0b5f_0._value if not local_t2p_l2348_bc727b0b5f_0._state else local_t2p_l2348_bc727b0b5f_0.get()
        local_t2p_l2349_f13839ddf0_1 = local_t2p_l2349_f13839ddf0_1._value if not local_t2p_l2349_f13839ddf0_1._state else local_t2p_l2349_f13839ddf0_1.get()
        local_t2p_l2350_da6fda5d85_2 = local_t2p_l2350_da6fda5d85_2._value if not local_t2p_l2350_da6fda5d85_2._state else local_t2p_l2350_da6fda5d85_2.get()
        local_t2p_l2351_6554d40a5d_3 = local_t2p_l2351_6554d40a5d_3._value if not local_t2p_l2351_6554d40a5d_3._state else local_t2p_l2351_6554d40a5d_3.get()
        local_t2p_l2352_17d3714f0e_4 = local_t2p_l2352_17d3714f0e_4._value if not local_t2p_l2352_17d3714f0e_4._state else local_t2p_l2352_17d3714f0e_4.get()
        local_t2p_l2353_543e622721_5 = local_t2p_l2353_543e622721_5._value if not local_t2p_l2353_543e622721_5._state else local_t2p_l2353_543e622721_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4, unit_51fda80c043a, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4 = True
    try:
        value_7 = local_t2p_l2348_bc727b0b5f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2349_f13839ddf0_1
        value_10 = local_t2p_l2350_da6fda5d85_2
        value_11 = local_t2p_l2352_17d3714f0e_4
        value_12 = local_t2p_l2351_6554d40a5d_3
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2353_543e622721_5
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1(state, value_8, value_9, value_10, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1(state, local_t2p_l2483_0218ec63cd_0, local_t2p_l2484_685fbd6362_1, local_t2p_l2485_7e5f9709db_2, local_t2p_l2486_f5e8b2ce39_3, local_t2p_l2487_86a6c07906_4, local_t2p_l2488_bd340704ae_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1"
    if not _by_value:
        local_t2p_l2483_0218ec63cd_0 = local_t2p_l2483_0218ec63cd_0._value if not local_t2p_l2483_0218ec63cd_0._state else local_t2p_l2483_0218ec63cd_0.get()
        local_t2p_l2484_685fbd6362_1 = local_t2p_l2484_685fbd6362_1._value if not local_t2p_l2484_685fbd6362_1._state else local_t2p_l2484_685fbd6362_1.get()
        local_t2p_l2485_7e5f9709db_2 = local_t2p_l2485_7e5f9709db_2._value if not local_t2p_l2485_7e5f9709db_2._state else local_t2p_l2485_7e5f9709db_2.get()
        local_t2p_l2486_f5e8b2ce39_3 = local_t2p_l2486_f5e8b2ce39_3._value if not local_t2p_l2486_f5e8b2ce39_3._state else local_t2p_l2486_f5e8b2ce39_3.get()
        local_t2p_l2487_86a6c07906_4 = local_t2p_l2487_86a6c07906_4._value if not local_t2p_l2487_86a6c07906_4._state else local_t2p_l2487_86a6c07906_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1 = True
    try:
        value_7 = local_t2p_l2483_0218ec63cd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2484_685fbd6362_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2485_7e5f9709db_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2487_86a6c07906_4
        value_14 = local_t2p_l2486_f5e8b2ce39_3
        value_15 = _Cell(value_14)
        value_16 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_306061bfe6(state, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232(state, local_t2p_l2489_cb340ed380_0, local_t2p_l2490_26289bbcad_1, local_t2p_l2491_5427362200_2, local_t2p_l2492_b9faeb7ac9_3, local_t2p_l2493_7c5d8d9b30_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232"
    if not _by_value:
        local_t2p_l2490_26289bbcad_1 = local_t2p_l2490_26289bbcad_1._value if not local_t2p_l2490_26289bbcad_1._state else local_t2p_l2490_26289bbcad_1.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232 = True
    try:
        value_6 = local_t2p_l2490_26289bbcad_1
        local_t2p_l2494_0722de456a_6 = value_6
        value_8 = local_t2p_l2494_0722de456a_6
        value_9 = "values"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2495_13b9f85965_11 = value_11
        value_13 = local_t2p_l2494_0722de456a_6
        value_14 = local_t2p_l2495_13b9f85965_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2496_cc2474c345_15 = value_15
        value_17 = local_t2p_l2496_cc2474c345_15
        value_18 = local_t2p_l2494_0722de456a_6
        value_19 = local_t2p_l2495_13b9f85965_11
        value_20 = _Vector([], 0)
        local_t2p_l2497_7055b39e26_20 = _Cell(value_20)
        value_22 = local_t2p_l2497_7055b39e26_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d(state, local_t2p_l2585_fc2b3daa9a_0, local_t2p_l2586_cf1c9b0c7a_1, local_t2p_l2587_8e0a1c6a47_2, local_t2p_l2588_fa62c119a8_3, local_t2p_l2589_df2f43f6e6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d"
    if not _by_value:
        local_t2p_l2585_fc2b3daa9a_0 = local_t2p_l2585_fc2b3daa9a_0._value if not local_t2p_l2585_fc2b3daa9a_0._state else local_t2p_l2585_fc2b3daa9a_0.get()
        local_t2p_l2588_fa62c119a8_3 = local_t2p_l2588_fa62c119a8_3._value if not local_t2p_l2588_fa62c119a8_3._state else local_t2p_l2588_fa62c119a8_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d, unit_232313f05355, unit_27d69b177c91, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "iterator", False, True)
        local_t2p_l2590_bb4a26d32c_6 = value_6
        value_8 = local_t2p_l2590_bb4a26d32c_6
        value_9 = local_t2p_l2588_fa62c119a8_3
        local_t2p_l2591_aaceddaff7_9 = value_9
        value_11 = local_t2p_l2591_aaceddaff7_9
        value_12 = "keys"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l2592_7f88551ed6_14 = value_14
        value_16 = local_t2p_l2591_aaceddaff7_9
        value_17 = local_t2p_l2592_7f88551ed6_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l2593_ab8eb839e7_18 = value_18
        value_20 = local_t2p_l2593_ab8eb839e7_18
        value_21 = local_t2p_l2591_aaceddaff7_9
        value_22 = local_t2p_l2592_7f88551ed6_14
        value_23 = _Vector([], 0)
        local_t2p_l2594_ea5c1a321f_23 = _Cell(value_23)
        value_25 = local_t2p_l2594_ea5c1a321f_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_26, True)
        value_28 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_28, True)
        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2595_59b0245e7d_30 = value_30
        value_32 = local_t2p_l2595_59b0245e7d_30
        value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "iterator", True)
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_34, True)
        value_36 = local_t2p_l2585_fc2b3daa9a_0
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l2588_fa62c119a8_3
        value_39 = _Cell(value_38)
        def value_40(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                value_43 = capture1._value if not capture1._state else capture1.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                return value_40(value_42, value_45)
            return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79), (state, capture0, capture1,))
        value_46 = value_40(value_37, value_39)
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_46, True)
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27(state, value_32, value_35, value_47, "value", True)
        value_49 = local_t2p_l2595_59b0245e7d_30
        value_50 = local_t2p_l2585_fc2b3daa9a_0
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l2588_fa62c119a8_3
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l2590_bb4a26d32c_6
        value_55 = _Cell(value_54)
        def value_56(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_57 = capture0._value if not capture0._state else capture0.get()
                value_58 = _Cell(value_57)
                value_59 = capture1._value if not capture1._state else capture1.get()
                value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                value_61 = _Cell(value_60)
                value_62 = capture2._value if not capture2._state else capture2.get()
                value_63 = _Cell(value_62)
                return value_56(value_58, value_61, value_63)
            return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095), (state, capture0, capture1, capture2,))
        value_64 = value_56(value_51, value_53, value_55)
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "next", 0.0, "", False, True, value_64, True)
        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_49, "next", value_65, True)
        value_67 = local_t2p_l2595_59b0245e7d_30
        value_68 = value_67
        return value_68
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58(state, local_t2p_l2691_ee8c6adba1_0, local_t2p_l2692_e1e290e3f5_1, local_t2p_l2693_d067ca8720_2, local_t2p_l2694_94d6806fe5_3, local_t2p_l2695_12184df097_4, local_t2p_l2696_da3bdc5dc8_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58"
    if not _by_value:
        local_t2p_l2692_e1e290e3f5_1 = local_t2p_l2692_e1e290e3f5_1._value if not local_t2p_l2692_e1e290e3f5_1._state else local_t2p_l2692_e1e290e3f5_1.get()
        local_t2p_l2693_d067ca8720_2 = local_t2p_l2693_d067ca8720_2._value if not local_t2p_l2693_d067ca8720_2._state else local_t2p_l2693_d067ca8720_2.get()
        local_t2p_l2694_94d6806fe5_3 = local_t2p_l2694_94d6806fe5_3._value if not local_t2p_l2694_94d6806fe5_3._state else local_t2p_l2694_94d6806fe5_3.get()
        local_t2p_l2696_da3bdc5dc8_5 = local_t2p_l2696_da3bdc5dc8_5._value if not local_t2p_l2696_da3bdc5dc8_5._state else local_t2p_l2696_da3bdc5dc8_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2697_70b55e7beb_7 = value_7
        value_9 = local_t2p_l2697_70b55e7beb_7
        value_10 = local_t2p_l2694_94d6806fe5_3
        value_11 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "DRAFT_STATE", True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_12, True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_13, True)
        value_15 = local_t2p_l2693_d067ca8720_2
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = local_t2p_l2697_70b55e7beb_7
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l2698_3ee82b5c41_21 = _Cell(value_21)
        value_23 = local_t2p_l2698_3ee82b5c41_21
        value_24 = value_23
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_16, value_17, value_24, "assertUnrevoked", True, True)
        value_26 = local_t2p_l2694_94d6806fe5_3
        local_t2p_l2699_dcd247604c_26 = value_26
        value_28 = local_t2p_l2699_dcd247604c_26
        value_29 = "has"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l2700_963f2ce52c_31 = value_31
        value_33 = local_t2p_l2699_dcd247604c_26
        value_34 = local_t2p_l2700_963f2ce52c_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l2701_0416e5801a_35 = value_35
        value_37 = local_t2p_l2701_0416e5801a_35
        value_38 = local_t2p_l2699_dcd247604c_26
        value_39 = local_t2p_l2700_963f2ce52c_31
        value_40 = local_t2p_l2696_da3bdc5dc8_5
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_41], 1)
        local_t2p_l2702_74a5f46753_42 = _Cell(value_42)
        value_44 = local_t2p_l2702_74a5f46753_42
        value_45 = value_44
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_45, True)
        value_47 = value_46
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        value_49 = not (value_48)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        if value_52:
            value_53 = local_t2p_l2692_e1e290e3f5_1
            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_56 = local_t2p_l2697_70b55e7beb_7
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            value_58 = _Cell(value_57)
            value_59 = _Vector([value_58], 1)
            local_t2p_l2703_35e1611b86_59 = _Cell(value_59)
            value_61 = local_t2p_l2703_35e1611b86_59
            value_62 = value_61
            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_54, value_55, value_62, "prepareSetCopy", True, True)
            def value_64():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_64()
                return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
            value_65 = value_64()
            value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767", "markChanged", 1.0, "", True, True, value_65, True)
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_68 = local_t2p_l2697_70b55e7beb_7
            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
            value_70 = _Cell(value_69)
            value_71 = _Vector([value_70], 1)
            local_t2p_l2704_e3d5486f4a_71 = _Cell(value_71)
            value_73 = local_t2p_l2704_e3d5486f4a_71
            value_74 = value_73
            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_66, value_67, value_74, "markChanged", True, True)
            value_76 = local_t2p_l2697_70b55e7beb_7
            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "copy_", True)
            local_t2p_l2705_9b2d67f8e4_78 = value_78
            value_80 = local_t2p_l2705_9b2d67f8e4_78
            value_81 = "add"
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
            value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
            local_t2p_l2706_55f5b296e8_83 = value_83
            value_85 = local_t2p_l2705_9b2d67f8e4_78
            value_86 = local_t2p_l2706_55f5b296e8_83
            value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
            local_t2p_l2707_133509a3b6_87 = value_87
            value_89 = local_t2p_l2707_133509a3b6_87
            value_90 = local_t2p_l2705_9b2d67f8e4_78
            value_91 = local_t2p_l2706_55f5b296e8_83
            value_92 = local_t2p_l2696_da3bdc5dc8_5
            value_93 = _Cell(value_92)
            value_94 = _Vector([value_93], 1)
            local_t2p_l2708_7eb380109d_94 = _Cell(value_94)
            value_96 = local_t2p_l2708_7eb380109d_94
            value_97 = value_96
            value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_97, True)
            value_99 = value_98
        else:
            pass
        value_100 = local_t2p_l2694_94d6806fe5_3
        return value_100
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_101
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905(state, local_t2p_l2752_685f9fc9f1_0, local_t2p_l2753_88e58148f8_1, local_t2p_l2754_1df047e3be_2, local_t2p_l2755_79742ea864_3, local_t2p_l2756_a687941855_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905"
    if not _by_value:
        local_t2p_l2753_88e58148f8_1 = local_t2p_l2753_88e58148f8_1._value if not local_t2p_l2753_88e58148f8_1._state else local_t2p_l2753_88e58148f8_1.get()
        local_t2p_l2754_1df047e3be_2 = local_t2p_l2754_1df047e3be_2._value if not local_t2p_l2754_1df047e3be_2._state else local_t2p_l2754_1df047e3be_2.get()
        local_t2p_l2755_79742ea864_3 = local_t2p_l2755_79742ea864_3._value if not local_t2p_l2755_79742ea864_3._state else local_t2p_l2755_79742ea864_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2757_7ba9223c18_6 = value_6
        value_8 = local_t2p_l2757_7ba9223c18_6
        value_9 = local_t2p_l2755_79742ea864_3
        value_10 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "DRAFT_STATE", True)
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_11, True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_12, True)
        value_14 = local_t2p_l2754_1df047e3be_2
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = local_t2p_l2757_7ba9223c18_6
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l2758_f5d91774b8_20 = _Cell(value_20)
        value_22 = local_t2p_l2758_f5d91774b8_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_23, "assertUnrevoked", True, True)
        def value_25():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_25()
            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_26 = value_25()
        value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_26, True)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = local_t2p_l2757_7ba9223c18_6
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l2759_472d1a6e05_32 = _Cell(value_32)
        value_34 = local_t2p_l2759_472d1a6e05_32
        value_35 = value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_27, value_28, value_35, "latest", True, True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "size", True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        if value_38:
            value_39 = local_t2p_l2753_88e58148f8_1
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_42 = local_t2p_l2757_7ba9223c18_6
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
            value_44 = _Cell(value_43)
            value_45 = _Vector([value_44], 1)
            local_t2p_l2760_3893f0115c_45 = _Cell(value_45)
            value_47 = local_t2p_l2760_3893f0115c_45
            value_48 = value_47
            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_40, value_41, value_48, "prepareSetCopy", True, True)
            def value_50():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_50()
                return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
            value_51 = value_50()
            value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767", "markChanged", 1.0, "", True, True, value_51, True)
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_54 = local_t2p_l2757_7ba9223c18_6
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_56], 1)
            local_t2p_l2761_29827b4a27_57 = _Cell(value_57)
            value_59 = local_t2p_l2761_29827b4a27_57
            value_60 = value_59
            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_60, "markChanged", True, True)
            value_62 = local_t2p_l2757_7ba9223c18_6
            value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
            value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "copy_", True)
            local_t2p_l2762_59a0f9d829_64 = value_64
            value_66 = local_t2p_l2762_59a0f9d829_64
            value_67 = "clear"
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
            value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_66, value_68, True)
            local_t2p_l2763_b1d3a21de2_69 = value_69
            value_71 = local_t2p_l2762_59a0f9d829_64
            value_72 = local_t2p_l2763_b1d3a21de2_69
            value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_71, value_72, True)
            local_t2p_l2764_72bd61a0ff_73 = value_73
            value_75 = local_t2p_l2764_72bd61a0ff_73
            value_76 = local_t2p_l2762_59a0f9d829_64
            value_77 = local_t2p_l2763_b1d3a21de2_69
            value_78 = _Vector([], 0)
            local_t2p_l2765_0ccec465b3_78 = _Cell(value_78)
            value_80 = local_t2p_l2765_0ccec465b3_78
            value_81 = value_80
            value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_75, value_76, value_77, value_81, True)
            value_83 = value_82
        else:
            pass
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_84
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053(state, local_t2p_l2766_626e1d221d_0, local_t2p_l2767_ae24c9406f_1, local_t2p_l2768_93acb6b521_2, local_t2p_l2769_022f3063b1_3, local_t2p_l2770_a2500dc49a_4, local_t2p_l2771_750fd8f00f_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053"
    if not _by_value:
        local_t2p_l2766_626e1d221d_0 = local_t2p_l2766_626e1d221d_0._value if not local_t2p_l2766_626e1d221d_0._state else local_t2p_l2766_626e1d221d_0.get()
        local_t2p_l2767_ae24c9406f_1 = local_t2p_l2767_ae24c9406f_1._value if not local_t2p_l2767_ae24c9406f_1._state else local_t2p_l2767_ae24c9406f_1.get()
        local_t2p_l2768_93acb6b521_2 = local_t2p_l2768_93acb6b521_2._value if not local_t2p_l2768_93acb6b521_2._state else local_t2p_l2768_93acb6b521_2.get()
        local_t2p_l2769_022f3063b1_3 = local_t2p_l2769_022f3063b1_3._value if not local_t2p_l2769_022f3063b1_3._state else local_t2p_l2769_022f3063b1_3.get()
        local_t2p_l2770_a2500dc49a_4 = local_t2p_l2770_a2500dc49a_4._value if not local_t2p_l2770_a2500dc49a_4._state else local_t2p_l2770_a2500dc49a_4.get()
    try:
        value_7 = local_t2p_l2766_626e1d221d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2767_ae24c9406f_1
        value_10 = local_t2p_l2768_93acb6b521_2
        value_11 = local_t2p_l2770_a2500dc49a_4
        value_12 = local_t2p_l2769_022f3063b1_3
        value_13 = _Cell(value_12)
        value_14 = fn____npm_cache_packages_77ff974cddf37ce0f2_0c077e1905(state, value_8, value_9, value_10, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649(state, local_t2p_l2784_ded9404392_0, local_t2p_l2785_fac439e9ff_1, local_t2p_l2786_55dffeaa26_2, local_t2p_l2787_f079a6e465_3, local_t2p_l2788_78c6117885_4, local_t2p_l2789_79f1c14a75_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649"
    if not _by_value:
        local_t2p_l2784_ded9404392_0 = local_t2p_l2784_ded9404392_0._value if not local_t2p_l2784_ded9404392_0._state else local_t2p_l2784_ded9404392_0.get()
        local_t2p_l2785_fac439e9ff_1 = local_t2p_l2785_fac439e9ff_1._value if not local_t2p_l2785_fac439e9ff_1._state else local_t2p_l2785_fac439e9ff_1.get()
        local_t2p_l2786_55dffeaa26_2 = local_t2p_l2786_55dffeaa26_2._value if not local_t2p_l2786_55dffeaa26_2._state else local_t2p_l2786_55dffeaa26_2.get()
        local_t2p_l2787_f079a6e465_3 = local_t2p_l2787_f079a6e465_3._value if not local_t2p_l2787_f079a6e465_3._state else local_t2p_l2787_f079a6e465_3.get()
        local_t2p_l2788_78c6117885_4 = local_t2p_l2788_78c6117885_4._value if not local_t2p_l2788_78c6117885_4._state else local_t2p_l2788_78c6117885_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649 = True
    try:
        value_7 = local_t2p_l2784_ded9404392_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2785_fac439e9ff_1
        value_10 = local_t2p_l2786_55dffeaa26_2
        value_11 = local_t2p_l2788_78c6117885_4
        value_12 = local_t2p_l2787_f079a6e465_3
        value_13 = _Cell(value_12)
        value_14 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca(state, value_8, value_9, value_10, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183(state, local_t2p_l2902_bd0ea40e7b_0, local_t2p_l2903_7675bd90fe_1, local_t2p_l2904_3277d39b56_2, local_t2p_l2905_f27de97a05_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183"
    if not _by_value:
        local_t2p_l2902_bd0ea40e7b_0 = local_t2p_l2902_bd0ea40e7b_0._value if not local_t2p_l2902_bd0ea40e7b_0._state else local_t2p_l2902_bd0ea40e7b_0.get()
        local_t2p_l2903_7675bd90fe_1 = local_t2p_l2903_7675bd90fe_1._value if not local_t2p_l2903_7675bd90fe_1._state else local_t2p_l2903_7675bd90fe_1.get()
        local_t2p_l2905_f27de97a05_3 = local_t2p_l2905_f27de97a05_3._value if not local_t2p_l2905_f27de97a05_3._state else local_t2p_l2905_f27de97a05_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183, unit_51fda80c043a, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183 = True
    try:
        value_5 = local_t2p_l2903_7675bd90fe_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2905_f27de97a05_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2902_bd0ea40e7b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2905_f27de97a05_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_adc87cf9a1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92, unit_73e301235121, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_5ed4cfe00c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:30641", "enableMapSet", 0.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
