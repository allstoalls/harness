# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299, unit_02e8c38ac988, unit_5eff9a3dc39c, unit_74c57addc6ff, unit_8708833b1cd3, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299 = True
    try:
        value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_2, value_4, value_6, value_8, value_10], 5)
        local_t2p_l18_8601e4b9fd_11 = _Cell(value_11)
        value_13 = local_t2p_l18_8601e4b9fd_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca, unit_201ee838ff6f, unit_259fa5880ff7, unit_5f1acd6a945c, unit_8667e5abd78d, unit_a653669a8ed1
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_4 as unit_8667e5abd78d
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_9 as unit_a653669a8ed1
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca = True
    try:
        def value_1():
            def invoke():
                return unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_mo_fafb3bcfd9(state)
            def clone():
                return value_1()
            return _Function(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_mo_fafb3bcfd9, invoke, clone, state._function_code(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_mo_fafb3bcfd9), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Service", "@deepseek-ai/cordis", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_mo_58b2148208(state)
            def clone():
                return value_5()
            return _Function(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_mo_58b2148208, invoke, clone, state._function_code(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_mo_58b2148208), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNullable", "@deepseek-ai/cosmokit", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_mo_0f41327190(state)
            def clone():
                return value_9()
            return _Function(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_mo_0f41327190, invoke, clone, state._function_code(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_mo_0f41327190), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Entry", "./entry.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0(state)
            def clone():
                return value_13()
            return _Function(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0, invoke, clone, state._function_code(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "EntryTree", "./tree.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873(state)
            def clone():
                return value_17()
            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "EntryValidationError", "./utils.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873(state)
            def clone():
                return value_21()
            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "formatIssues", "./utils.ts", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873(state)
            def clone():
                return value_25()
            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "formatLocation", "./utils.ts", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873(state)
            def clone():
                return value_29()
            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "relocate", "./utils.ts", value_30, True)
        value_32 = _Cell(value_31)
        def value_33():
            def invoke():
                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873(state)
            def clone():
                return value_33()
            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_mo_369165d873), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "validateOptions", "./utils.ts", value_34, True)
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32, value_36], 9)
        local_t2p_l20_414de710bd_37 = _Cell(value_37)
        value_39 = local_t2p_l20_414de710bd_37
        return value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3 = True
    try:
        value_3 = local_t2p_l29_4c5d1997b2_1
        value_4 = local_t2p_l29_4c5d1997b2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_me_353ca4c8d5 = False
def fn_vendor_loader_src_config_group_ts_t2p_me_353ca4c8d5(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_me_353ca4c8d5"
    if not _by_value:
        local_t2p_l91_73f9084c56_1 = local_t2p_l91_73f9084c56_1._value if not local_t2p_l91_73f9084c56_1._state else local_t2p_l91_73f9084c56_1.get()
        local_t2p_l92_887e886a3b_2 = local_t2p_l92_887e886a3b_2._value if not local_t2p_l92_887e886a3b_2._state else local_t2p_l92_887e886a3b_2.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_me_353ca4c8d5, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f0ba9b9a908a, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_me_353ca4c8d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_me_353ca4c8d5 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "location", False, True)
        local_t2p_l93_bae8f70828_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "frames", False, True)
        local_t2p_l94_457d2acd90_6 = value_6
        value_8 = local_t2p_l93_bae8f70828_4
        value_9 = local_t2p_l91_73f9084c56_1
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "tree", True)
        local_t2p_l95_83189293b8_10 = value_10
        value_12 = local_t2p_l95_83189293b8_10
        value_13 = "getLocation"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l96_15cb31a92e_15 = value_15
        value_17 = local_t2p_l95_83189293b8_10
        value_18 = local_t2p_l96_15cb31a92e_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l97_710aa6b62f_19 = value_19
        value_21 = local_t2p_l97_710aa6b62f_19
        value_22 = local_t2p_l95_83189293b8_10
        value_23 = local_t2p_l96_15cb31a92e_15
        value_24 = local_t2p_l92_887e886a3b_2
        value_25 = _Cell(value_24)
        value_26 = _Vector([], 0)
        local_t2p_l98_fb80d8a83a_26 = _Cell(value_26)
        value_28 = local_t2p_l98_fb80d8a83a_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_25, value_31], 2)
        local_t2p_l99_92f082e013_32 = _Cell(value_32)
        value_34 = local_t2p_l99_92f082e013_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_35, True)
        value_37 = value_36
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_37, True)
        value_39 = local_t2p_l94_457d2acd90_6
        value_40 = local_t2p_l93_bae8f70828_4
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_44 = "    at "
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            value_46 = local_t2p_l92_887e886a3b_2
            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_46, True)
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_47, True)
            value_49 = " ("
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
            value_51 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
            value_51 = value_51._value if not value_51._state else value_51.get()
            value_52 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_51, "formatLocation", "formatLocation", True)
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_54 = local_t2p_l93_bae8f70828_4
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_56], 1)
            local_t2p_l100_b145b592de_57 = _Cell(value_57)
            value_59 = local_t2p_l100_b145b592de_57
            value_60 = value_59
            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_60, "formatLocation", True, True)
            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_61, True)
            value_63 = ")"
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
            value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_62, value_64, True)
            value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_65, True)
            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_48, value_66, True)
            value_68 = _Cell(value_67)
            value_69 = _Vector([value_68], 1)
            local_t2p_l101_11840e347f_69 = _Cell(value_69)
            value_71 = local_t2p_l101_11840e347f_69
            value_72 = value_71
            value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_72, True)
            value_43 = value_73
        else:
            value_74 = _Vector([], 0)
            local_t2p_l102_cfdbf1cea5_74 = _Cell(value_74)
            value_76 = local_t2p_l102_cfdbf1cea5_74
            value_77 = value_76
            value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_77, True)
            value_43 = value_78
        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_43, True)
        value_80 = _Vector([], 0)
        local_t2p_l103_c6600a5705_80 = _Cell(value_80)
        value_82 = local_t2p_l103_c6600a5705_80
        value_83 = local_t2p_l94_457d2acd90_6
        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
        value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_82, value_84, True)
        value_86 = local_t2p_l103_c6600a5705_80
        value_87 = local_t2p_l91_73f9084c56_1
        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "ctx", True)
        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_88, "fiber", True)
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "entry", True)
        local_t2p_l104_7e36effbcb_90 = value_90
        value_92 = local_t2p_l104_7e36effbcb_90
        value_93 = value_92.tag
        value_94 = value_93 == 0
        value_95 = value_94
        if not value_94:
            value_96 = local_t2p_l104_7e36effbcb_90
            value_97 = value_96.tag
            value_98 = value_97 == 1
            value_95 = value_98
        if value_95:
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_99 = value_100
        else:
            value_101 = local_t2p_l104_7e36effbcb_90
            local_t2p_l105_94afa48e74_101 = value_101
            value_103 = local_t2p_l105_94afa48e74_101
            value_104 = "getOuterStack"
            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
            value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_103, value_105, True)
            local_t2p_l106_ce297db04e_106 = value_106
            value_108 = local_t2p_l105_94afa48e74_101
            value_109 = local_t2p_l106_ce297db04e_106
            value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_108, value_109, True)
            local_t2p_l107_4e12ac27c8_110 = value_110
            value_112 = local_t2p_l107_4e12ac27c8_110
            value_113 = local_t2p_l105_94afa48e74_101
            value_114 = local_t2p_l106_ce297db04e_106
            value_115 = _Vector([], 0)
            local_t2p_l108_d9cd7b3475_115 = _Cell(value_115)
            value_117 = local_t2p_l108_d9cd7b3475_115
            value_118 = value_117
            value_119 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_112, value_113, value_114, value_118, True)
            value_120 = value_119
            value_99 = value_120
        value_121 = value_99
        local_t2p_l109_9cb708f1bd_121 = value_121
        value_123 = local_t2p_l109_9cb708f1bd_121
        value_124 = value_123.tag
        value_125 = value_124 == 0
        value_126 = value_125
        if not value_125:
            value_127 = local_t2p_l109_9cb708f1bd_121
            value_128 = value_127.tag
            value_129 = value_128 == 1
            value_126 = value_129
        if value_126:
            value_131 = _Vector([], 0)
            local_t2p_l110_ea352cdc7a_131 = _Cell(value_131)
            value_133 = local_t2p_l110_ea352cdc7a_131
            value_134 = value_133
            value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_134, True)
            value_130 = value_135
        else:
            value_136 = local_t2p_l109_9cb708f1bd_121
            value_130 = value_136
        value_137 = value_130
        value_138 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_86, value_137, True)
        value_139 = local_t2p_l103_c6600a5705_80
        value_140 = value_139
        value_141 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_140, True)
        return value_141
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_142
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_53b8cb10e8 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_53b8cb10e8(state, local_t2p_l210_0f00f135c2_0, local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2, local_t2p_l213_82c75efeee_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_53b8cb10e8"
    if not _by_value:
        local_t2p_l210_0f00f135c2_0 = local_t2p_l210_0f00f135c2_0._value if not local_t2p_l210_0f00f135c2_0._state else local_t2p_l210_0f00f135c2_0.get()
        local_t2p_l211_804722c2e7_1 = local_t2p_l211_804722c2e7_1._value if not local_t2p_l211_804722c2e7_1._state else local_t2p_l211_804722c2e7_1.get()
        local_t2p_l212_c44a312e45_2 = local_t2p_l212_c44a312e45_2._value if not local_t2p_l212_c44a312e45_2._state else local_t2p_l212_c44a312e45_2.get()
        local_t2p_l213_82c75efeee_3 = local_t2p_l213_82c75efeee_3._value if not local_t2p_l213_82c75efeee_3._state else local_t2p_l213_82c75efeee_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_53b8cb10e8, unit_259fa5880ff7, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_53b8cb10e8:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_53b8cb10e8 = True
    try:
        value_5 = local_t2p_l213_82c75efeee_3
        value_6 = local_t2p_l213_82c75efeee_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = local_t2p_l210_0f00f135c2_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l211_804722c2e7_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l212_c44a312e45_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea, invoke, clone, state._function_code(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_fn_695715ffd1 = False
def fn_vendor_loader_src_config_group_ts_t2p_fn_695715ffd1(state, local_t2p_l214_0cab2ba1c0_0, local_t2p_l215_d22d0faa12_1, local_t2p_l216_8c17a7d239_2, local_t2p_l217_b4ca42f6f8_3, local_t2p_l218_d0778f7314_4, local_t2p_l219_02df5149c4_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_fn_695715ffd1"
    if not _by_value:
        local_t2p_l215_d22d0faa12_1 = local_t2p_l215_d22d0faa12_1._value if not local_t2p_l215_d22d0faa12_1._state else local_t2p_l215_d22d0faa12_1.get()
        local_t2p_l219_02df5149c4_5 = local_t2p_l219_02df5149c4_5._value if not local_t2p_l219_02df5149c4_5._state else local_t2p_l219_02df5149c4_5.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_695715ffd1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_695715ffd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_695715ffd1 = True
    try:
        value_7 = local_t2p_l215_d22d0faa12_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "logger", True)
        local_t2p_l220_e44eb8cb0e_9 = value_9
        value_11 = local_t2p_l220_e44eb8cb0e_9
        value_12 = "error"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l221_d6c300ab65_14 = value_14
        value_16 = local_t2p_l220_e44eb8cb0e_9
        value_17 = local_t2p_l221_d6c300ab65_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l222_6f0d581dde_18 = value_18
        value_20 = local_t2p_l222_6f0d581dde_18
        value_21 = local_t2p_l220_e44eb8cb0e_9
        value_22 = local_t2p_l221_d6c300ab65_14
        value_23 = local_t2p_l219_02df5149c4_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l223_5ab93ccfa9_25 = _Cell(value_25)
        value_27 = local_t2p_l223_5ab93ccfa9_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_4b0ccd1cba = False
def fn_vendor_loader_src_config_group_ts_t2p_as_4b0ccd1cba(state, local_t2p_l297_2848b409cc_0, local_t2p_l298_485020c907_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_4b0ccd1cba"
    if not _by_value:
        local_t2p_l297_2848b409cc_0 = local_t2p_l297_2848b409cc_0._value if not local_t2p_l297_2848b409cc_0._state else local_t2p_l297_2848b409cc_0.get()
        local_t2p_l298_485020c907_1 = local_t2p_l298_485020c907_1._value if not local_t2p_l298_485020c907_1._state else local_t2p_l298_485020c907_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_4b0ccd1cba, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_939499ec50a1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_4b0ccd1cba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_6 as unit_939499ec50a1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_4b0ccd1cba = True
    try:
        value_3 = local_t2p_l298_485020c907_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l299_75376850f1_4 = value_4
        value_6 = local_t2p_l299_75376850f1_4
        value_7 = "ownKeys"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l300_5837fcac6d_9 = value_9
        value_11 = local_t2p_l299_75376850f1_4
        value_12 = local_t2p_l300_5837fcac6d_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l301_ffbfeb1fe0_13 = value_13
        value_15 = local_t2p_l301_ffbfeb1fe0_13
        value_16 = local_t2p_l299_75376850f1_4
        value_17 = local_t2p_l300_5837fcac6d_9
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l302_10e8864d93_18 = value_18
        value_20 = local_t2p_l302_10e8864d93_18
        value_21 = local_t2p_l298_485020c907_1
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, "oldMap_3293", True)
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_20, value_22, True)
        value_24 = local_t2p_l302_10e8864d93_18
        value_25 = local_t2p_l298_485020c907_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_25, "newMap_3425", True)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_24, value_26, True)
        value_28 = local_t2p_l302_10e8864d93_18
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l303_3e82642130_31 = _Cell(value_31)
        value_33 = local_t2p_l303_3e82642130_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_34, True)
        value_36 = value_35
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_36, True)
        value_38 = local_t2p_l298_485020c907_1
        value_39 = local_t2p_l297_2848b409cc_0
        value_40 = _Cell(value_39)
        def value_41(capture0):
            def invoke(argument1):
                return unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_as_fc483cef45(state, capture0, _Cell(argument1))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _Cell(value_42)
                return value_41(value_43)
            return _Function(unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_as_fc483cef45, invoke, clone, state._function_code(unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_as_fc483cef45), (state, capture0,))
        value_44 = value_41(value_40)
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_44, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_me_d32d9b7693 = False
def fn_vendor_loader_src_config_group_ts_t2p_me_d32d9b7693(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_me_d32d9b7693"
    if not _by_value:
        local_t2p_l375_d66d67585e_1 = local_t2p_l375_d66d67585e_1._value if not local_t2p_l375_d66d67585e_1._state else local_t2p_l375_d66d67585e_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_me_d32d9b7693, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_me_d32d9b7693:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_me_d32d9b7693 = True
    try:
        value_3 = local_t2p_l375_d66d67585e_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "data", True)
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_4, True)
        local_t2p_l376_fb16f85676_5 = value_5
        value_7 = local_t2p_l376_fb16f85676_5
        value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_7, 0.0, True)
        local_t2p_l377_3c3776ac74_8 = value_8
        value_10 = None
        try:
            try:
                while True:
                    value_12 = local_t2p_l377_3c3776ac74_8
                    value_13 = value_12 >= 0.0
                    value_14 = value_13
                    if not value_14:
                        break
                    try:
                        def value_15():
                            nonlocal local_t2p_l375_d66d67585e_1, local_t2p_l377_3c3776ac74_8
                            value_16 = local_t2p_l376_fb16f85676_5
                            value_17 = local_t2p_l377_3c3776ac74_8
                            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_16, value_17, True)
                            local_t2p_l378_4cbf8bf8ea_18 = value_18
                            value_20 = local_t2p_l375_d66d67585e_1
                            local_t2p_l379_bc5cb47596_20 = value_20
                            value_22 = local_t2p_l379_bc5cb47596_20
                            value_23 = "remove"
                            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
                            local_t2p_l380_2a14d53fa9_25 = value_25
                            value_27 = local_t2p_l379_bc5cb47596_20
                            value_28 = local_t2p_l380_2a14d53fa9_25
                            value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
                            local_t2p_l381_1f63369ed3_29 = value_29
                            value_31 = local_t2p_l381_1f63369ed3_29
                            value_32 = local_t2p_l379_bc5cb47596_20
                            value_33 = local_t2p_l380_2a14d53fa9_25
                            value_34 = local_t2p_l378_4cbf8bf8ea_18
                            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "id", True)
                            value_36 = _Cell(value_35)
                            value_37 = True
                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                            value_39 = _Cell(value_38)
                            value_40 = _Vector([value_36, value_39], 2)
                            local_t2p_l382_eec980ca0d_40 = _Cell(value_40)
                            value_42 = local_t2p_l382_eec980ca0d_40
                            value_43 = value_42
                            value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_43, True)
                            value_45 = value_44
                        value_15()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_46():
                            nonlocal local_t2p_l375_d66d67585e_1, local_t2p_l377_3c3776ac74_8
                            value_47 = local_t2p_l376_fb16f85676_5
                            value_48 = local_t2p_l377_3c3776ac74_8
                            value_49 = value_48 + 1.0
                            value_50 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_47, value_49, True)
                            local_t2p_l377_3c3776ac74_8 = value_50
                        value_46()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l383_c3ad26a57c_50 = _Cell(value_11.value)
                    value_52 = None
                    try:
                        try:
                            def value_54():
                                nonlocal local_t2p_l375_d66d67585e_1, local_t2p_l377_3c3776ac74_8
                                value_55 = local_t2p_l376_fb16f85676_5
                                value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_55, True)
                            value_54()
                        except _Thrown as value_53:
                            if value_53.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l384_0b8bfe78f7_56 = _Cell(value_53.value)
                            else:
                                raise
                    except BaseException as value_53:
                        value_52 = value_53
                    if not isinstance(value_52, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_52):
                                pass
                        except BaseException as value_53:
                            value_52 = value_53
                    if value_52 is not None:
                        raise value_52
                    value_58 = local_t2p_l383_c3ad26a57c_50._value if not local_t2p_l383_c3ad26a57c_50._state else local_t2p_l383_c3ad26a57c_50.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_58, True)
                else:
                    raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    value_59 = local_t2p_l376_fb16f85676_5
                    value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_59, True)
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_61)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f"
    if not _by_value:
        local_t2p_l431_a3c7a6ae7b_0 = local_t2p_l431_a3c7a6ae7b_0._value if not local_t2p_l431_a3c7a6ae7b_0._state else local_t2p_l431_a3c7a6ae7b_0.get()
        local_t2p_l432_a407c87dff_1 = local_t2p_l432_a407c87dff_1._value if not local_t2p_l432_a407c87dff_1._state else local_t2p_l432_a407c87dff_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f, unit_55be0e491afa, unit_a28d0c353178, unit_ac2a4879f67a, unit_af0c78dd9a56
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_2 as unit_55be0e491afa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_e as unit_af0c78dd9a56
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f = True
    try:
        value_3 = local_t2p_l432_a407c87dff_1
        value_4 = local_t2p_l431_a3c7a6ae7b_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l432_a407c87dff_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6, True)
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_ca_2c5f8e2b86(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                return value_9(value_11, value_14)
            return _Function(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_ca_2c5f8e2b86, invoke, clone, state._function_code(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_ca_2c5f8e2b86), (state, capture0, capture1,))
        value_15 = value_9(value_5, value_8)
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_15, True)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_16, True)
        value_18 = local_t2p_l432_a407c87dff_1
        value_19 = local_t2p_l431_a3c7a6ae7b_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1):
                return unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6(state, capture0, _Cell(argument1))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6, invoke, clone, state._function_code(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e = False
def fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e(state, local_t2p_l469_aa49a37ac2_0, local_t2p_l470_0dc2b312c2_1, local_t2p_l471_c83676c4ec_2, local_t2p_l472_0e053d156a_3, local_t2p_l473_c953517ffb_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e"
    if not _by_value:
        local_t2p_l469_aa49a37ac2_0 = local_t2p_l469_aa49a37ac2_0._value if not local_t2p_l469_aa49a37ac2_0._state else local_t2p_l469_aa49a37ac2_0.get()
        local_t2p_l470_0dc2b312c2_1 = local_t2p_l470_0dc2b312c2_1._value if not local_t2p_l470_0dc2b312c2_1._state else local_t2p_l470_0dc2b312c2_1.get()
        local_t2p_l471_c83676c4ec_2 = local_t2p_l471_c83676c4ec_2._value if not local_t2p_l471_c83676c4ec_2._state else local_t2p_l471_c83676c4ec_2.get()
        local_t2p_l472_0e053d156a_3 = local_t2p_l472_0e053d156a_3._value if not local_t2p_l472_0e053d156a_3._state else local_t2p_l472_0e053d156a_3.get()
        local_t2p_l473_c953517ffb_4 = local_t2p_l473_c953517ffb_4._value if not local_t2p_l473_c953517ffb_4._state else local_t2p_l473_c953517ffb_4.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e, unit_51fda80c043a, unit_55be0e491afa, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_2 as unit_55be0e491afa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e = True
    try:
        value_6 = local_t2p_l469_aa49a37ac2_0
        value_7 = local_t2p_l471_c83676c4ec_2
        value_8 = local_t2p_l470_0dc2b312c2_1
        value_9 = local_t2p_l472_0e053d156a_3
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        value_11 = local_t2p_l472_0e053d156a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        value_13 = local_t2p_l473_c953517ffb_4
        value_14 = unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5(state, value_6, value_7, value_8, value_10, value_12, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ex_11c0588c0c = False
def fn_vendor_loader_src_config_group_ts_t2p_ex_11c0588c0c(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ex_11c0588c0c"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ex_11c0588c0c, unit_4851991deb95
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ex_11c0588c0c:
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ex_11c0588c0c = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_group_ts__initi_1cee57eaa4 = False
def fn_vendor_loader_src_config_group_ts__initi_1cee57eaa4(state) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts__initi_1cee57eaa4"
    global _linked_fn_vendor_loader_src_config_group_ts__initi_1cee57eaa4, unit_259fa5880ff7
    if not _linked_fn_vendor_loader_src_config_group_ts__initi_1cee57eaa4:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        _linked_fn_vendor_loader_src_config_group_ts__initi_1cee57eaa4 = True
    try:
        value_1 = unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts__initi_c4dfa43757(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
