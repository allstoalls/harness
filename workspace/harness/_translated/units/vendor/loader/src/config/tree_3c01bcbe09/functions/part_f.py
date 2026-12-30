# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f = False
def fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f"
    if not _by_value:
        local_t2p_l44_98e87f3811_3 = local_t2p_l44_98e87f3811_3._value if not local_t2p_l44_98e87f3811_3._state else local_t2p_l44_98e87f3811_3.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f, unit_3d0c4d3b503e, unit_4389df72674e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tree", False, True)
        local_t2p_l45_43479e4ff3_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l46_1d7e83e9bb_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "group", False, True)
        local_t2p_l47_e24738c294_9 = value_9
        value_11 = local_t2p_l44_98e87f3811_3
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "parent", True)
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_12, True)
        local_t2p_l48_6e13c3f6c3_13 = value_13
        value_15 = local_t2p_l45_43479e4ff3_5
        value_16 = local_t2p_l48_6e13c3f6c3_13
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "tree", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17, True)
        value_19 = local_t2p_l46_1d7e83e9bb_7
        value_20 = local_t2p_l44_98e87f3811_3
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l49_dfa465f779_22 = _Cell(value_22)
        value_24 = local_t2p_l49_dfa465f779_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_25, True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_26, True)
        value_28 = local_t2p_l47_e24738c294_9
        value_29 = local_t2p_l44_98e87f3811_3
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "subgroup", True)
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30, True)
        value_32 = local_t2p_l47_e24738c294_9
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        local_t2p_l50_a93244f920_33 = value_33
        value_35 = local_t2p_l50_a93244f920_33
        value_36 = value_35.tag
        value_37 = value_36 == 0
        value_38 = value_37
        if not value_37:
            value_39 = local_t2p_l50_a93244f920_33
            value_40 = value_39.tag
            value_41 = value_40 == 1
            value_38 = value_41
        if value_38:
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_42 = value_43
        else:
            value_44 = local_t2p_l50_a93244f920_33
            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "tree", True)
            value_42 = value_45
        value_46 = value_42
        value_47 = local_t2p_l45_43479e4ff3_5
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_46, value_48, True)
        value_50 = not (value_49)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
        if value_53:
            value_54 = local_t2p_l46_1d7e83e9bb_7
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            raise _Return(value_55)
        else:
            pass
        value_56 = local_t2p_l47_e24738c294_9
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "data", True)
        value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_58, True)
        local_t2p_l51_495981ac44_59 = value_59
        value_61 = local_t2p_l51_495981ac44_59
        value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_61, 0.0, True)
        local_t2p_l52_4223434bf1_62 = value_62
        value_64 = None
        try:
            try:
                while True:
                    value_66 = local_t2p_l52_4223434bf1_62
                    value_67 = value_66 >= 0.0
                    value_68 = value_67
                    if not value_68:
                        break
                    try:
                        def value_69():
                            nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l52_4223434bf1_62
                            value_70 = local_t2p_l51_495981ac44_59
                            value_71 = local_t2p_l52_4223434bf1_62
                            value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_70, value_71, True)
                            local_t2p_l53_5fc9cb59f5_72 = value_72
                            value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "member", False, True)
                            local_t2p_l54_0591951947_74 = value_74
                            value_76 = local_t2p_l54_0591951947_74
                            value_77 = local_t2p_l45_43479e4ff3_5
                            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
                            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "store", True)
                            value_80 = local_t2p_l53_5fc9cb59f5_72
                            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "id", True)
                            value_82 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_79, value_81, True)
                            value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_82, True)
                            value_84 = local_t2p_l54_0591951947_74
                            value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84, True)
                            local_t2p_l55_88de113ff7_85 = value_85
                            value_87 = local_t2p_l55_88de113ff7_85
                            value_88 = value_87.tag
                            value_89 = value_88 == 0
                            value_90 = value_89
                            if not value_89:
                                value_91 = local_t2p_l55_88de113ff7_85
                                value_92 = value_91.tag
                                value_93 = value_92 == 1
                                value_90 = value_93
                            if value_90:
                                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_94 = value_95
                            else:
                                value_96 = local_t2p_l55_88de113ff7_85
                                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "parent", True)
                                value_94 = value_97
                            value_98 = value_94
                            value_99 = local_t2p_l47_e24738c294_9
                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
                            value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_98, value_100, True)
                            value_102 = value_101
                            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103, True)
                            if value_104:
                                value_105 = local_t2p_l46_1d7e83e9bb_7
                                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
                                local_t2p_l56_3eec12e389_106 = value_106
                                value_108 = local_t2p_l56_3eec12e389_106
                                value_109 = "push"
                                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                                value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_108, value_110, True)
                                local_t2p_l57_b6d032597d_111 = value_111
                                value_113 = local_t2p_l56_3eec12e389_106
                                value_114 = local_t2p_l57_b6d032597d_111
                                value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_113, value_114, True)
                                local_t2p_l58_6c79e4146d_115 = value_115
                                value_117 = local_t2p_l58_6c79e4146d_115
                                value_118 = local_t2p_l56_3eec12e389_106
                                value_119 = local_t2p_l57_b6d032597d_111
                                value_120 = _Vector([], 0)
                                local_t2p_l59_1390630493_120 = _Cell(value_120)
                                value_122 = local_t2p_l59_1390630493_120
                                def value_123():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_123()
                                    return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659), (state, ))
                                value_124 = value_123()
                                value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_tree_ts:2595", "members", 1.0, "", True, True, value_124, True)
                                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_127 = local_t2p_l54_0591951947_74
                                value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
                                value_129 = _Cell(value_128)
                                value_130 = _Vector([value_129], 1)
                                local_t2p_l60_9f8a8b22eb_130 = _Cell(value_130)
                                value_132 = local_t2p_l60_9f8a8b22eb_130
                                value_133 = value_132
                                value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_125, value_126, value_133, "members", True, True)
                                value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_122, value_134, True)
                                value_136 = local_t2p_l59_1390630493_120
                                value_137 = value_136
                                value_138 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_117, value_118, value_119, value_137, True)
                                value_139 = value_138
                            else:
                                pass
                        value_69()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_140():
                            nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l52_4223434bf1_62
                            value_141 = local_t2p_l51_495981ac44_59
                            value_142 = local_t2p_l52_4223434bf1_62
                            value_143 = value_142 + 1.0
                            value_144 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_141, value_143, True)
                            local_t2p_l52_4223434bf1_62 = value_144
                        value_140()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_65:
                if value_65.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l61_2f58a2b6a6_144 = _Cell(value_65.value)
                    value_146 = None
                    try:
                        try:
                            def value_148():
                                nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l52_4223434bf1_62
                                value_149 = local_t2p_l51_495981ac44_59
                                value_150 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_149, True)
                            value_148()
                        except _Thrown as value_147:
                            if value_147.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l62_b3013a9588_150 = _Cell(value_147.value)
                            else:
                                raise
                    except BaseException as value_147:
                        value_146 = value_147
                    if not isinstance(value_146, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_146):
                                pass
                        except BaseException as value_147:
                            value_146 = value_147
                    if value_146 is not None:
                        raise value_146
                    value_152 = local_t2p_l61_2f58a2b6a6_144._value if not local_t2p_l61_2f58a2b6a6_144._state else local_t2p_l61_2f58a2b6a6_144.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_152, True)
                else:
                    raise
        except BaseException as value_65:
            value_64 = value_65
        if not isinstance(value_64, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_64):
                    value_153 = local_t2p_l51_495981ac44_59
                    value_154 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_153, True)
            except BaseException as value_65:
                value_64 = value_65
        if value_64 is not None:
            raise value_64
        value_155 = local_t2p_l46_1d7e83e9bb_7
        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
        raise _Return(value_156)
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_157)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f(state) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f, unit_015e0cf98f5c, unit_02e8c38ac988, unit_1aaeea0ca1e1, unit_3828966b44ff, unit_3839177a7474, unit_4389df72674e, unit_4d89f1d7a209, unit_4ff413ae5149, unit_51fda80c043a, unit_73e301235121, unit_76d469c7caf5, unit_8bbb157562b1, unit_940be905919c, unit_978244ecfe9e, unit_9c1b629d12e9, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b3bec980459e, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_ebc3f4144a38, unit_f30d94d6f390, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f = True
    try:
        value_1 = state.global_vendor_loader_src_config_tree_ts_driveLe_7b0bf06918
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[A-Za-z]:[\\\\/]/", True)
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_2, True)
        value_4 = state.global_vendor_loader_src_config_tree_ts_ModuleN_e331663224
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ModuleNotFoundError", False, True)
        local_t2p_l63_db453540ac_5 = value_5
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        local_t2p_l64_adcd6ff785_7 = value_7
        value_9 = local_t2p_l63_db453540ac_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l64_adcd6ff785_7
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                value_18 = _Cell(value_17)
                return value_13(value_15, value_18)
            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = local_t2p_l64_adcd6ff785_7
        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "ModuleNotFoundError", value_19, value_20, True)
        local_t2p_l65_f9c133897b_21 = value_21
        value_23 = local_t2p_l65_f9c133897b_21
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "prototype", True)
        local_t2p_l66_5e235f308e_24 = value_24
        value_26 = local_t2p_l63_db453540ac_5
        value_27 = local_t2p_l65_f9c133897b_21
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_27, True)
        value_29 = local_t2p_l65_f9c133897b_21
        value_30 = value_29
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_4, value_30, True)
        value_32 = state.global_vendor_loader_src_config_tree_ts_EntryTr_9c76d05a2c
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "EntryTree", False, True)
        local_t2p_l67_c324e1f797_33 = value_33
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l68_7c1e8a52bd_35 = value_35
        value_37 = local_t2p_l67_c324e1f797_33
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1, argument2, argument3):
                return fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _Cell(value_40)
                return value_39(value_41)
            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc), (state, capture0,))
        value_42 = value_39(value_38)
        value_43 = local_t2p_l68_7c1e8a52bd_35
        value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "EntryTree", value_42, value_43, True)
        local_t2p_l69_b7c6e616fa_44 = value_44
        value_46 = local_t2p_l69_b7c6e616fa_44
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "prototype", True)
        local_t2p_l70_df915044d4_47 = value_47
        value_49 = local_t2p_l70_df915044d4_47
        value_50 = local_t2p_l67_c324e1f797_33
        value_51 = _Cell(value_50)
        def value_52(capture0):
            def invoke(argument1, argument2):
                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_53 = capture0._value if not capture0._state else capture0.get()
                value_54 = _Cell(value_53)
                return value_52(value_54)
            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc), (state, capture0,))
        value_55 = value_52(value_51)
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_55, True)
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_49, "context", value_56, value_57, False, True)
        value_59 = local_t2p_l70_df915044d4_47
        value_60 = local_t2p_l67_c324e1f797_33
        value_61 = _Cell(value_60)
        def value_62(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_63 = capture0._value if not capture0._state else capture0.get()
                value_64 = _Cell(value_63)
                return value_62(value_64)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec), (state, capture0,))
        value_65 = value_62(value_61)
        value_66 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e(state, "entries", 0.0, "", value_65, True)
        value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_59, "entries", value_66, True)
        value_68 = local_t2p_l70_df915044d4_47
        value_69 = local_t2p_l67_c324e1f797_33
        value_70 = _Cell(value_69)
        def value_71(capture0):
            def invoke(argument1, argument2):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_72 = capture0._value if not capture0._state else capture0.get()
                value_73 = _Cell(value_72)
                return value_71(value_73)
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e), (state, capture0,))
        value_74 = value_71(value_70)
        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "getTasks", 0.0, value_74, True)
        value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_68, "getTasks", value_75, True)
        value_77 = local_t2p_l70_df915044d4_47
        value_78 = local_t2p_l67_c324e1f797_33
        value_79 = _Cell(value_78)
        def value_80(capture0):
            def invoke(argument1, argument2):
                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_81 = capture0._value if not capture0._state else capture0.get()
                value_82 = _Cell(value_81)
                return value_80(value_82)
            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93), (state, capture0,))
        value_83 = value_80(value_79)
        value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "await", 0.0, value_83, True)
        value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_77, "await", value_84, True)
        value_86 = local_t2p_l70_df915044d4_47
        value_87 = local_t2p_l67_c324e1f797_33
        value_88 = _Cell(value_87)
        def value_89(capture0):
            def invoke(argument1, argument2):
                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_90 = capture0._value if not capture0._state else capture0.get()
                value_91 = _Cell(value_90)
                return value_89(value_91)
            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_cal_7162d2b31c), (state, capture0,))
        value_92 = value_89(value_88)
        value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "ensureId", 1.0, value_92, True)
        value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_86, "ensureId", value_93, True)
        value_95 = local_t2p_l70_df915044d4_47
        value_96 = local_t2p_l67_c324e1f797_33
        value_97 = _Cell(value_96)
        def value_98(capture0):
            def invoke(argument1, argument2):
                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_99 = capture0._value if not capture0._state else capture0.get()
                value_100 = _Cell(value_99)
                return value_98(value_100)
            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1), (state, capture0,))
        value_101 = value_98(value_97)
        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "resolve", 1.0, value_101, True)
        value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_95, "resolve", value_102, True)
        value_104 = local_t2p_l70_df915044d4_47
        value_105 = local_t2p_l67_c324e1f797_33
        value_106 = _Cell(value_105)
        def value_107(capture0):
            def invoke(argument1, argument2):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_108 = capture0._value if not capture0._state else capture0.get()
                value_109 = _Cell(value_108)
                return value_107(value_109)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a), (state, capture0,))
        value_110 = value_107(value_106)
        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "resolveGroup", 1.0, value_110, True)
        value_112 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_104, "resolveGroup", value_111, True)
        value_113 = local_t2p_l70_df915044d4_47
        value_114 = local_t2p_l67_c324e1f797_33
        value_115 = _Cell(value_114)
        def value_116(capture0):
            def invoke(argument1, argument2):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_117 = capture0._value if not capture0._state else capture0.get()
                value_118 = _Cell(value_117)
                return value_116(value_118)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_4c6e6bc7ec), (state, capture0,))
        value_119 = value_116(value_115)
        value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "create", 1.0, value_119, True)
        value_121 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_113, "create", value_120, True)
        value_122 = local_t2p_l70_df915044d4_47
        value_123 = local_t2p_l67_c324e1f797_33
        value_124 = _Cell(value_123)
        def value_125(capture0):
            def invoke(argument1, argument2):
                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_126 = capture0._value if not capture0._state else capture0.get()
                value_127 = _Cell(value_126)
                return value_125(value_127)
            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd), (state, capture0,))
        value_128 = value_125(value_124)
        value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "remove", 1.0, value_128, True)
        value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_122, "remove", value_129, True)
        value_131 = local_t2p_l70_df915044d4_47
        value_132 = local_t2p_l67_c324e1f797_33
        value_133 = _Cell(value_132)
        def value_134(capture0):
            def invoke(argument1, argument2):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_135 = capture0._value if not capture0._state else capture0.get()
                value_136 = _Cell(value_135)
                return value_134(value_136)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73), (state, capture0,))
        value_137 = value_134(value_133)
        value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "update", 4.0, value_137, True)
        value_139 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_131, "update", value_138, True)
        value_140 = local_t2p_l70_df915044d4_47
        value_141 = local_t2p_l67_c324e1f797_33
        value_142 = _Cell(value_141)
        def value_143(capture0):
            def invoke(argument1, argument2):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_144 = capture0._value if not capture0._state else capture0.get()
                value_145 = _Cell(value_144)
                return value_143(value_145)
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d), (state, capture0,))
        value_146 = value_143(value_142)
        value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "import", 2.0, value_146, True)
        value_148 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_140, "import", value_147, True)
        value_149 = local_t2p_l70_df915044d4_47
        value_150 = local_t2p_l67_c324e1f797_33
        value_151 = _Cell(value_150)
        def value_152(capture0):
            def invoke(argument1, argument2):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_153 = capture0._value if not capture0._state else capture0.get()
                value_154 = _Cell(value_153)
                return value_152(value_154)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844), (state, capture0,))
        value_155 = value_152(value_151)
        value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "getLocation", 2.0, value_155, True)
        value_157 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_149, "getLocation", value_156, True)
        value_158 = local_t2p_l67_c324e1f797_33
        value_159 = local_t2p_l69_b7c6e616fa_44
        value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_158, value_159, True)
        value_161 = local_t2p_l69_b7c6e616fa_44
        local_t2p_l71_410ee583b3_161 = value_161
        value_163 = local_t2p_l69_b7c6e616fa_44
        value_164 = ":"
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
        value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_163, "sep", value_165, True)
        value_167 = local_t2p_l69_b7c6e616fa_44
        value_168 = value_167
        value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_168, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861 = False
def fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3, local_t2p_l147_f90dc91665_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861"
    if not _by_value:
        local_t2p_l147_f90dc91665_4 = local_t2p_l147_f90dc91665_4._value if not local_t2p_l147_f90dc91665_4._state else local_t2p_l147_f90dc91665_4.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861 = True
    try:
        value_6 = local_t2p_l147_f90dc91665_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "_initTask", True)
        local_t2p_l148_6d4368a803_7 = value_7
        value_9 = local_t2p_l148_6d4368a803_7
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_12 = local_t2p_l148_6d4368a803_7
            value_11 = value_12
        else:
            value_13 = local_t2p_l147_f90dc91665_4
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "fiber", True)
            local_t2p_l149_a3697c3e83_14 = value_14
            value_16 = local_t2p_l149_a3697c3e83_14
            value_17 = value_16.tag
            value_18 = value_17 == 0
            value_19 = value_18
            if not value_18:
                value_20 = local_t2p_l149_a3697c3e83_14
                value_21 = value_20.tag
                value_22 = value_21 == 1
                value_19 = value_22
            if value_19:
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_23 = value_24
            else:
                value_25 = local_t2p_l149_a3697c3e83_14
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "inertia", True)
                value_23 = value_26
            value_27 = value_23
            value_11 = value_27
        value_28 = value_11
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c(state, local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c"
    if not _by_value:
        local_t2p_l203_4e0e49947a_0 = local_t2p_l203_4e0e49947a_0._value if not local_t2p_l203_4e0e49947a_0._state else local_t2p_l203_4e0e49947a_0.get()
        local_t2p_l204_5d2babe075_1 = local_t2p_l204_5d2babe075_1._value if not local_t2p_l204_5d2babe075_1._state else local_t2p_l204_5d2babe075_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c = True
    try:
        value_3 = local_t2p_l204_5d2babe075_1
        value_4 = local_t2p_l203_4e0e49947a_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d(state, local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d"
    if not _by_value:
        local_t2p_l307_165bfd6498_0 = local_t2p_l307_165bfd6498_0._value if not local_t2p_l307_165bfd6498_0._state else local_t2p_l307_165bfd6498_0.get()
        local_t2p_l308_3e54626ab3_1 = local_t2p_l308_3e54626ab3_1._value if not local_t2p_l308_3e54626ab3_1._state else local_t2p_l308_3e54626ab3_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d, unit_4389df72674e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d = True
    try:
        value_3 = local_t2p_l308_3e54626ab3_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l308_3e54626ab3_1
            value_7 = local_t2p_l307_165bfd6498_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l308_3e54626ab3_1
            value_15 = local_t2p_l307_165bfd6498_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663(state, local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663"
    if not _by_value:
        local_t2p_l313_f74b5ddcdd_0 = local_t2p_l313_f74b5ddcdd_0._value if not local_t2p_l313_f74b5ddcdd_0._state else local_t2p_l313_f74b5ddcdd_0.get()
        local_t2p_l314_1c638b37ab_1 = local_t2p_l314_1c638b37ab_1._value if not local_t2p_l314_1c638b37ab_1._state else local_t2p_l314_1c638b37ab_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663, unit_0562ff66fac8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f0ba9b9a908a, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663 = True
    try:
        value_3 = local_t2p_l314_1c638b37ab_1
        value_4 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "validateOptions", "validateOptions", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l314_1c638b37ab_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "options_5465", True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l313_f74b5ddcdd_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "EntryTree", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "sep", True)
        value_13 = _Cell(value_12)
        value_14 = True
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_9, value_13, value_16], 3)
        local_t2p_l315_124c45f2b1_17 = _Cell(value_17)
        value_19 = local_t2p_l315_124c45f2b1_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_20, "validateOptions", True, True)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_21, True)
        value_23 = local_t2p_l314_1c638b37ab_1
        value_24 = local_t2p_l313_f74b5ddcdd_0
        value_25 = _Cell(value_24)
        def value_26(capture0):
            def invoke(argument1):
                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7(state, capture0, _Cell(argument1))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                return value_26(value_28)
            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7), (state, capture0,))
        value_29 = value_26(value_25)
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_29, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7"
    if not _by_value:
        local_t2p_l420_2323411c5e_0 = local_t2p_l420_2323411c5e_0._value if not local_t2p_l420_2323411c5e_0._state else local_t2p_l420_2323411c5e_0.get()
        local_t2p_l421_8683cd7679_1 = local_t2p_l421_8683cd7679_1._value if not local_t2p_l421_8683cd7679_1._state else local_t2p_l421_8683cd7679_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7, unit_1aaeea0ca1e1, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d49a1320c7 = True
    try:
        value_3 = local_t2p_l421_8683cd7679_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "member_7278", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "subgroup", True)
        local_t2p_l422_e0d8907585_5 = value_5
        value_7 = "tree"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        local_t2p_l423_fc274b76e1_8 = value_8
        value_10 = local_t2p_l421_8683cd7679_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, "target_6693", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "tree", True)
        local_t2p_l424_7b20a309d4_12 = value_12
        value_14 = local_t2p_l422_e0d8907585_5
        value_15 = local_t2p_l423_fc274b76e1_8
        value_16 = local_t2p_l424_7b20a309d4_12
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_14, value_15, value_16, True, True)
        value_18 = local_t2p_l424_7b20a309d4_12
        value_19 = value_18
        value_20 = value_19
        value_21 = local_t2p_l421_8683cd7679_1
        value_22 = local_t2p_l420_2323411c5e_0
        value_23 = _Cell(value_22)
        def value_24(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875(state, capture0, _Cell(argument1))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _Cell(value_25)
                return value_24(value_26)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875), (state, capture0,))
        value_27 = value_24(value_23)
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_27, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41(state, local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41"
    if not _by_value:
        local_t2p_l437_889804e607_0 = local_t2p_l437_889804e607_0._value if not local_t2p_l437_889804e607_0._state else local_t2p_l437_889804e607_0.get()
        local_t2p_l438_aa2616c465_1 = local_t2p_l438_aa2616c465_1._value if not local_t2p_l438_aa2616c465_1._state else local_t2p_l438_aa2616c465_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41 = True
    try:
        value_3 = local_t2p_l438_aa2616c465_1
        value_4 = local_t2p_l437_889804e607_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80(state, local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80"
    if not _by_value:
        local_t2p_l476_ffeb3cef7b_0 = local_t2p_l476_ffeb3cef7b_0._value if not local_t2p_l476_ffeb3cef7b_0._state else local_t2p_l476_ffeb3cef7b_0.get()
        local_t2p_l477_c38470c0d3_1 = local_t2p_l477_c38470c0d3_1._value if not local_t2p_l477_c38470c0d3_1._state else local_t2p_l477_c38470c0d3_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80, unit_3d0c4d3b503e, unit_4ff413ae5149, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80 = True
    try:
        value_3 = local_t2p_l477_c38470c0d3_1
        value_4 = local_t2p_l477_c38470c0d3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "target_6693", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "tree", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "store", True)
        value_8 = local_t2p_l477_c38470c0d3_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "id_6850", True)
        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_7, value_9, True)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_10, True)
        value_12 = local_t2p_l477_c38470c0d3_1
        value_13 = local_t2p_l476_ffeb3cef7b_0
        value_14 = _Cell(value_13)
        def value_15(capture0):
            def invoke(argument1):
                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2(state, capture0, _Cell(argument1))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                return value_15(value_17)
            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2), (state, capture0,))
        value_18 = value_15(value_14)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607(state, local_t2p_l542_38d677de85_0, local_t2p_l543_2f6cc98940_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607"
    if not _by_value:
        local_t2p_l542_38d677de85_0 = local_t2p_l542_38d677de85_0._value if not local_t2p_l542_38d677de85_0._state else local_t2p_l542_38d677de85_0.get()
        local_t2p_l543_2f6cc98940_1 = local_t2p_l543_2f6cc98940_1._value if not local_t2p_l543_2f6cc98940_1._state else local_t2p_l543_2f6cc98940_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607 = True
    try:
        value_3 = local_t2p_l543_2f6cc98940_1
        value_4 = local_t2p_l543_2f6cc98940_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "legacy_6464", value_5, True)
        value_7 = local_t2p_l543_2f6cc98940_1
        value_8 = local_t2p_l542_38d677de85_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e(state, local_t2p_l567_87123bd059_0, local_t2p_l568_4d938ee070_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e"
    if not _by_value:
        local_t2p_l567_87123bd059_0 = local_t2p_l567_87123bd059_0._value if not local_t2p_l567_87123bd059_0._state else local_t2p_l567_87123bd059_0.get()
        local_t2p_l568_4d938ee070_1 = local_t2p_l568_4d938ee070_1._value if not local_t2p_l568_4d938ee070_1._state else local_t2p_l568_4d938ee070_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e, unit_4ff413ae5149, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e = True
    try:
        value_3 = local_t2p_l568_4d938ee070_1
        value_4 = local_t2p_l568_4d938ee070_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:6342:6364:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l568_4d938ee070_1
        value_8 = local_t2p_l567_87123bd059_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c(state, local_t2p_l573_faea95a5e7_0, local_t2p_l574_0796ad2be3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c"
    if not _by_value:
        local_t2p_l573_faea95a5e7_0 = local_t2p_l573_faea95a5e7_0._value if not local_t2p_l573_faea95a5e7_0._state else local_t2p_l573_faea95a5e7_0.get()
        local_t2p_l574_0796ad2be3_1 = local_t2p_l574_0796ad2be3_1._value if not local_t2p_l574_0796ad2be3_1._state else local_t2p_l574_0796ad2be3_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c, unit_015e0cf98f5c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c = True
    try:
        value_3 = local_t2p_l574_0796ad2be3_1
        value_4 = local_t2p_l574_0796ad2be3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "id_6286", value_5, True)
        value_7 = local_t2p_l574_0796ad2be3_1
        value_8 = local_t2p_l573_faea95a5e7_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_9cf77f2f6c), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b(state, local_t2p_l736_ceda6febf0_0, local_t2p_l737_ae3796d40f_1, local_t2p_l738_fd51c84d26_2, local_t2p_l739_4aee615c49_3, local_t2p_l740_230f100a43_4, local_t2p_l741_e8080ec6eb_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b"
    if not _by_value:
        local_t2p_l736_ceda6febf0_0 = local_t2p_l736_ceda6febf0_0._value if not local_t2p_l736_ceda6febf0_0._state else local_t2p_l736_ceda6febf0_0.get()
        local_t2p_l737_ae3796d40f_1 = local_t2p_l737_ae3796d40f_1._value if not local_t2p_l737_ae3796d40f_1._state else local_t2p_l737_ae3796d40f_1.get()
        local_t2p_l738_fd51c84d26_2 = local_t2p_l738_fd51c84d26_2._value if not local_t2p_l738_fd51c84d26_2._state else local_t2p_l738_fd51c84d26_2.get()
        local_t2p_l739_4aee615c49_3 = local_t2p_l739_4aee615c49_3._value if not local_t2p_l739_4aee615c49_3._state else local_t2p_l739_4aee615c49_3.get()
        local_t2p_l740_230f100a43_4 = local_t2p_l740_230f100a43_4._value if not local_t2p_l740_230f100a43_4._state else local_t2p_l740_230f100a43_4.get()
        local_t2p_l741_e8080ec6eb_5 = local_t2p_l741_e8080ec6eb_5._value if not local_t2p_l741_e8080ec6eb_5._state else local_t2p_l741_e8080ec6eb_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b, unit_3839177a7474, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0f6655850b = True
    try:
        value_7 = local_t2p_l741_e8080ec6eb_5
        value_8 = local_t2p_l736_ceda6febf0_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l737_ae3796d40f_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l738_fd51c84d26_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l739_4aee615c49_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l740_230f100a43_4
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                value_26 = capture3._value if not capture3._state else capture3.get()
                value_27 = _Cell(value_26)
                value_28 = capture4._value if not capture4._state else capture4.get()
                value_29 = _Cell(value_28)
                return value_18(value_21, value_23, value_25, value_27, value_29)
            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380), (state, capture0, capture1, capture2, capture3, capture4,))
        value_30 = value_18(value_9, value_11, value_13, value_15, value_17)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc = False
def fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc(state, local_t2p_l982_9f3ce3e41f_0, local_t2p_l983_a39571ced0_1, local_t2p_l984_4cbc439eff_2, local_t2p_l985_b7ab385b8e_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc"
    if not _by_value:
        local_t2p_l982_9f3ce3e41f_0 = local_t2p_l982_9f3ce3e41f_0._value if not local_t2p_l982_9f3ce3e41f_0._state else local_t2p_l982_9f3ce3e41f_0.get()
        local_t2p_l983_a39571ced0_1 = local_t2p_l983_a39571ced0_1._value if not local_t2p_l983_a39571ced0_1._state else local_t2p_l983_a39571ced0_1.get()
        local_t2p_l984_4cbc439eff_2 = local_t2p_l984_4cbc439eff_2._value if not local_t2p_l984_4cbc439eff_2._state else local_t2p_l984_4cbc439eff_2.get()
        local_t2p_l985_b7ab385b8e_3 = local_t2p_l985_b7ab385b8e_3._value if not local_t2p_l985_b7ab385b8e_3._state else local_t2p_l985_b7ab385b8e_3.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc, unit_51fda80c043a, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_con_9660ffb0bc = True
    try:
        value_5 = local_t2p_l982_9f3ce3e41f_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l983_a39571ced0_1
        value_8 = local_t2p_l984_4cbc439eff_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l985_b7ab385b8e_3
        value_11 = _Cell(value_10)
        value_12 = unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_cto_ca4ecf04d3(state, value_6, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value
