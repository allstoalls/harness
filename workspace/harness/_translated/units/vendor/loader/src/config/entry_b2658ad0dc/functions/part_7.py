# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d = False
def fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l6_67104717c4_6
        value_9 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_9 = _Cell(value_9)
        value_11 = local_t2p_l7_cf2c831fd4_9
        value_12 = value_11
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_12, True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_13, True)
        value_15 = local_t2p_l5_b0cb50bf84_4
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_15, True)
        local_t2p_l8_73d7c64049_16 = value_16
        value_18 = local_t2p_l8_73d7c64049_16
        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_18, 0.0, True)
        local_t2p_l9_48b1474cb7_19 = value_19
        value_21 = None
        try:
            try:
                while True:
                    value_23 = local_t2p_l9_48b1474cb7_19
                    value_24 = value_23 >= 0.0
                    value_25 = value_24
                    if not value_25:
                        break
                    try:
                        def value_26():
                            nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l9_48b1474cb7_19
                            value_27 = local_t2p_l8_73d7c64049_16
                            value_28 = local_t2p_l9_48b1474cb7_19
                            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_27, value_28, True)
                            value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_29, True)
                            local_t2p_l10_bfb1783f2d_30 = value_30
                            value_32 = local_t2p_l4_683efe3e44_3
                            value_33 = local_t2p_l10_bfb1783f2d_30
                            value_34 = value_33
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                            value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_32, value_35, True)
                            value_37 = value_36
                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
                            value_40 = not (value_39)
                            value_41 = value_40
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
                            if value_43:
                                raise _Continue()
                            else:
                                pass
                            value_44 = local_t2p_l6_67104717c4_6
                            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
                            local_t2p_l11_3de17e38ad_45 = value_45
                            value_47 = local_t2p_l11_3de17e38ad_45
                            value_48 = "push"
                            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                            value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
                            local_t2p_l12_ce5cecb714_50 = value_50
                            value_52 = local_t2p_l11_3de17e38ad_45
                            value_53 = local_t2p_l12_ce5cecb714_50
                            value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
                            local_t2p_l13_7c5e0b83ce_54 = value_54
                            value_56 = local_t2p_l13_7c5e0b83ce_54
                            value_57 = local_t2p_l11_3de17e38ad_45
                            value_58 = local_t2p_l12_ce5cecb714_50
                            value_59 = local_t2p_l10_bfb1783f2d_30
                            value_60 = value_59
                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                            value_62 = _Cell(value_61)
                            value_63 = local_t2p_l4_683efe3e44_3
                            value_64 = local_t2p_l10_bfb1783f2d_30
                            value_65 = value_64
                            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                            value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_63, value_66, True)
                            value_68 = _Cell(value_67)
                            value_69 = _Vector([value_62, value_68], 2)
                            local_t2p_l14_1e0578a88a_69 = _Cell(value_69)
                            value_71 = local_t2p_l14_1e0578a88a_69
                            value_72 = value_71
                            value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_72, True)
                            value_74 = _Cell(value_73)
                            value_75 = _Vector([value_74], 1)
                            local_t2p_l15_c11a0aeb31_75 = _Cell(value_75)
                            value_77 = local_t2p_l15_c11a0aeb31_75
                            value_78 = value_77
                            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_78, True)
                            value_80 = value_79
                            value_81 = local_t2p_l4_683efe3e44_3
                            value_82 = local_t2p_l10_bfb1783f2d_30
                            value_83 = value_82
                            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                            value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_81, value_84, True, True)
                            value_86 = value_85
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                        value_26()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_88():
                            nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l9_48b1474cb7_19
                            value_89 = local_t2p_l8_73d7c64049_16
                            value_90 = local_t2p_l9_48b1474cb7_19
                            value_91 = value_90 + 1.0
                            value_92 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_89, value_91, True)
                            local_t2p_l9_48b1474cb7_19 = value_92
                        value_88()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_22:
                if value_22.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l16_0ee134e0ea_92 = _Cell(value_22.value)
                    value_94 = None
                    try:
                        try:
                            def value_96():
                                nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l9_48b1474cb7_19
                                value_97 = local_t2p_l8_73d7c64049_16
                                value_98 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_97, True)
                            value_96()
                        except _Thrown as value_95:
                            if value_95.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l17_abcbcd630c_98 = _Cell(value_95.value)
                            else:
                                raise
                    except BaseException as value_95:
                        value_94 = value_95
                    if not isinstance(value_94, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_94):
                                pass
                        except BaseException as value_95:
                            value_94 = value_95
                    if value_94 is not None:
                        raise value_94
                    value_100 = local_t2p_l16_0ee134e0ea_92._value if not local_t2p_l16_0ee134e0ea_92._state else local_t2p_l16_0ee134e0ea_92.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_100, True)
                else:
                    raise
        except BaseException as value_22:
            value_21 = value_22
        if not isinstance(value_21, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_21):
                    value_101 = local_t2p_l8_73d7c64049_16
                    value_102 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_101, True)
            except BaseException as value_22:
                value_21 = value_22
        if value_21 is not None:
            raise value_21
        value_103 = local_t2p_l6_67104717c4_6
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        raise _Return(value_104)
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_105)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173, unit_02e8c38ac988, unit_5eff9a3dc39c, unit_8708833b1cd3, unit_b6c9d80ab5be, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src.config import diff_7af47fbe1c as unit_b6c9d80ab5be
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173 = True
    try:
        value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_2, value_4, value_6, value_8, value_10], 5)
        local_t2p_l62_b3013a9588_11 = _Cell(value_11)
        value_13 = local_t2p_l62_b3013a9588_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89, unit_2ba5cc3acfc5, unit_5050791fda55, unit_5286cd2fb179, unit_5f1acd6a945c, unit_73fb79184e9a, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89 = True
    try:
        def value_1():
            def invoke():
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc(state)
            def clone():
                return value_1()
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Context", "@deepseek-ai/cordis", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc(state)
            def clone():
                return value_5()
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ValidationError", "@deepseek-ai/cordis", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4(state)
            def clone():
                return value_9()
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "deepEqual", "@deepseek-ai/cosmokit", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4(state)
            def clone():
                return value_13()
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNullable", "@deepseek-ai/cosmokit", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4(state)
            def clone():
                return value_17()
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "updateVolatile", "@deepseek-ai/cosmokit", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4(state)
            def clone():
                return value_21()
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_mo_155da365d4), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "volatileEntries", "@deepseek-ai/cosmokit", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65(state)
            def clone():
                return value_25()
            return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "EntryTree", "./tree.ts", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65(state)
            def clone():
                return value_29()
            return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ModuleNotFoundError", "./tree.ts", value_30, True)
        value_32 = _Cell(value_31)
        def value_33():
            def invoke():
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
            def clone():
                return value_33()
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "evaluate", "./utils.ts", value_34, True)
        value_36 = _Cell(value_35)
        def value_37():
            def invoke():
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
            def clone():
                return value_37()
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "formatIssues", "./utils.ts", value_38, True)
        value_40 = _Cell(value_39)
        def value_41():
            def invoke():
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
            def clone():
                return value_41()
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
        value_42 = value_41()
        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "formatLocation", "./utils.ts", value_42, True)
        value_44 = _Cell(value_43)
        def value_45():
            def invoke():
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
            def clone():
                return value_45()
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
        value_46 = value_45()
        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isJsExpr", "./utils.ts", value_46, True)
        value_48 = _Cell(value_47)
        def value_49():
            def invoke():
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state)
            def clone():
                return value_49()
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311), (state, ))
        value_50 = value_49()
        value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "relocate", "./utils.ts", value_50, True)
        value_52 = _Cell(value_51)
        def value_53():
            def invoke():
                return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361(state)
            def clone():
                return value_53()
            return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361), (state, ))
        value_54 = value_53()
        value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "equalExceptVolatile", "./diff.ts", value_54, True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32, value_36, value_40, value_44, value_48, value_52, value_56], 14)
        local_t2p_l64_adcd6ff785_57 = _Cell(value_57)
        value_59 = local_t2p_l64_adcd6ff785_57
        return value_59
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
        local_t2p_l68_7c1e8a52bd_3 = local_t2p_l68_7c1e8a52bd_3._value if not local_t2p_l68_7c1e8a52bd_3._state else local_t2p_l68_7c1e8a52bd_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_f0f350a468 = True
    try:
        value_5 = local_t2p_l66_5e235f308e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l68_7c1e8a52bd_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l65_f9c133897b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l68_7c1e8a52bd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l68_7c1e8a52bd_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_loader_src_config_entry_ts_takeEn_430777c54d(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59"
    if not _by_value:
        local_t2p_l196_c7afb23433_0 = local_t2p_l196_c7afb23433_0._value if not local_t2p_l196_c7afb23433_0._state else local_t2p_l196_c7afb23433_0.get()
        local_t2p_l197_205f8a75d2_1 = local_t2p_l197_205f8a75d2_1._value if not local_t2p_l197_205f8a75d2_1._state else local_t2p_l197_205f8a75d2_1.get()
        local_t2p_l198_da5bf2b888_2 = local_t2p_l198_da5bf2b888_2._value if not local_t2p_l198_da5bf2b888_2._state else local_t2p_l198_da5bf2b888_2.get()
        local_t2p_l199_7c77063e68_3 = local_t2p_l199_7c77063e68_3._value if not local_t2p_l199_7c77063e68_3._state else local_t2p_l199_7c77063e68_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59 = True
    try:
        value_5 = local_t2p_l199_7c77063e68_3
        value_6 = local_t2p_l199_7c77063e68_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "name_4230", value_7, True)
        value_9 = local_t2p_l199_7c77063e68_3
        value_10 = local_t2p_l196_c7afb23433_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l197_205f8a75d2_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l198_da5bf2b888_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096(state, local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l235_26c22d455c_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096"
    if not _by_value:
        local_t2p_l232_30d45adcf1_0 = local_t2p_l232_30d45adcf1_0._value if not local_t2p_l232_30d45adcf1_0._state else local_t2p_l232_30d45adcf1_0.get()
        local_t2p_l233_e0ea624ee3_1 = local_t2p_l233_e0ea624ee3_1._value if not local_t2p_l233_e0ea624ee3_1._state else local_t2p_l233_e0ea624ee3_1.get()
        local_t2p_l234_99f8724dff_2 = local_t2p_l234_99f8724dff_2._value if not local_t2p_l234_99f8724dff_2._state else local_t2p_l234_99f8724dff_2.get()
        local_t2p_l235_26c22d455c_3 = local_t2p_l235_26c22d455c_3._value if not local_t2p_l235_26c22d455c_3._state else local_t2p_l235_26c22d455c_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096, unit_8f2114b967b5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096 = True
    try:
        value_5 = local_t2p_l235_26c22d455c_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "fiber_4182", "fiber", False, True)
        value_7 = local_t2p_l235_26c22d455c_3
        value_8 = local_t2p_l232_30d45adcf1_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l233_e0ea624ee3_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l234_99f8724dff_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_f650edabbc), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef(state, local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef"
    if not _by_value:
        local_t2p_l357_942e417ea2_0 = local_t2p_l357_942e417ea2_0._value if not local_t2p_l357_942e417ea2_0._state else local_t2p_l357_942e417ea2_0.get()
        local_t2p_l358_0a0b7adb78_1 = local_t2p_l358_0a0b7adb78_1._value if not local_t2p_l358_0a0b7adb78_1._state else local_t2p_l358_0a0b7adb78_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef = True
    try:
        value_3 = local_t2p_l358_0a0b7adb78_1
        value_4 = local_t2p_l358_0a0b7adb78_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "volatileOnly_5316", value_5, True)
        value_7 = local_t2p_l358_0a0b7adb78_1
        value_8 = local_t2p_l357_942e417ea2_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55"
    if not _by_value:
        local_t2p_l359_4d42653e51_0 = local_t2p_l359_4d42653e51_0._value if not local_t2p_l359_4d42653e51_0._state else local_t2p_l359_4d42653e51_0.get()
        local_t2p_l360_0fb3d2e78f_1 = local_t2p_l360_0fb3d2e78f_1._value if not local_t2p_l360_0fb3d2e78f_1._state else local_t2p_l360_0fb3d2e78f_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b6c9d80ab5be, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config import diff_7af47fbe1c as unit_b6c9d80ab5be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4a6de8dc55 = True
    try:
        value_3 = local_t2p_l360_0fb3d2e78f_1
        value_4 = local_t2p_l360_0fb3d2e78f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "changes_5057", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "length", True)
        value_7 = 1.0
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        local_t2p_l361_5f6d7b4964_11 = _Cell(value_11)
        while True:
            value_13 = True
            if not value_13:
                break
            try:
                value_14 = local_t2p_l361_5f6d7b4964_11._value if not local_t2p_l361_5f6d7b4964_11._state else local_t2p_l361_5f6d7b4964_11.get()
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
                if value_15:
                    value_16 = local_t2p_l360_0fb3d2e78f_1
                    value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, "changes_5057", True)
                    value_18 = 0.0
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                    value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_17, value_19, True)
                    value_21 = "config"
                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                    value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_22, True)
                    value_24 = value_23
                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
                    local_t2p_l361_5f6d7b4964_11._value = value_25
                    local_t2p_l361_5f6d7b4964_11._state = 0
                else:
                    raise _Break()
                value_26 = local_t2p_l361_5f6d7b4964_11._value if not local_t2p_l361_5f6d7b4964_11._state else local_t2p_l361_5f6d7b4964_11.get()
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
                if value_27:
                    value_28 = local_t2p_l360_0fb3d2e78f_1
                    value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_28, True)
                    value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "fiber", True)
                    value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "state", True)
                    value_32 = 2.0
                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
                    value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_31, value_33, True)
                    value_35 = value_34
                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                    local_t2p_l361_5f6d7b4964_11._value = value_36
                    local_t2p_l361_5f6d7b4964_11._state = 0
                else:
                    raise _Break()
                value_37 = local_t2p_l361_5f6d7b4964_11._value if not local_t2p_l361_5f6d7b4964_11._state else local_t2p_l361_5f6d7b4964_11.get()
                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
                if value_38:
                    value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l362_879b73cb89_39 = value_39
                    value_41 = local_t2p_l362_879b73cb89_39
                    value_42 = "getPrototypeOf"
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                    value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
                    local_t2p_l363_609a962c3d_44 = value_44
                    value_46 = local_t2p_l362_879b73cb89_39
                    value_47 = local_t2p_l363_609a962c3d_44
                    value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
                    local_t2p_l364_986e6144f4_48 = value_48
                    value_50 = local_t2p_l364_986e6144f4_48
                    value_51 = local_t2p_l362_879b73cb89_39
                    value_52 = local_t2p_l363_609a962c3d_44
                    value_53 = local_t2p_l360_0fb3d2e78f_1
                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_53, True)
                    value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "ctx", True)
                    value_56 = _Cell(value_55)
                    value_57 = _Vector([value_56], 1)
                    local_t2p_l365_dc11485d25_57 = _Cell(value_57)
                    value_59 = local_t2p_l365_dc11485d25_57
                    value_60 = value_59
                    value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_60, True)
                    value_62 = value_61
                    value_63 = local_t2p_l360_0fb3d2e78f_1
                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_63, True)
                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "parent", True)
                    value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "ctx", True)
                    value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_62, value_66, True)
                    value_68 = value_67
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                    local_t2p_l361_5f6d7b4964_11._value = value_69
                    local_t2p_l361_5f6d7b4964_11._state = 0
                else:
                    raise _Break()
                value_70 = local_t2p_l361_5f6d7b4964_11._value if not local_t2p_l361_5f6d7b4964_11._state else local_t2p_l361_5f6d7b4964_11.get()
                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
                if value_71:
                    value_72 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
                    value_72 = value_72._value if not value_72._state else value_72.get()
                    value_73 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_72, "equalExceptVolatile", "equalExceptVolatile", True)
                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_75 = local_t2p_l360_0fb3d2e78f_1
                    value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_75, "legacy_4640", True)
                    value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "config", True)
                    value_78 = _Cell(value_77)
                    value_79 = local_t2p_l360_0fb3d2e78f_1
                    value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_79, True)
                    value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "options", True)
                    value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "config", True)
                    value_83 = _Cell(value_82)
                    value_84 = local_t2p_l360_0fb3d2e78f_1
                    value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_84, True)
                    value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "fiber", True)
                    value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, "runtime", True)
                    local_t2p_l366_a68c10f84e_87 = value_87
                    value_89 = local_t2p_l366_a68c10f84e_87
                    value_90 = value_89.tag
                    value_91 = value_90 == 0
                    value_92 = value_91
                    if not value_91:
                        value_93 = local_t2p_l366_a68c10f84e_87
                        value_94 = value_93.tag
                        value_95 = value_94 == 1
                        value_92 = value_95
                    if value_92:
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_96 = value_97
                    else:
                        value_98 = local_t2p_l366_a68c10f84e_87
                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "Config", True)
                        value_96 = value_99
                    value_100 = value_96
                    value_101 = _Cell(value_100)
                    value_102 = _Vector([value_78, value_83, value_101], 3)
                    local_t2p_l367_14d9630820_102 = _Cell(value_102)
                    value_104 = local_t2p_l367_14d9630820_102
                    value_105 = value_104
                    value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_73, value_74, value_105, "equalExceptVolatile", True, True)
                    local_t2p_l361_5f6d7b4964_11._value = value_106
                    local_t2p_l361_5f6d7b4964_11._state = 0
                else:
                    raise _Break()
                raise _Break()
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
        value_107 = local_t2p_l361_5f6d7b4964_11._value if not local_t2p_l361_5f6d7b4964_11._state else local_t2p_l361_5f6d7b4964_11.get()
        value_108 = value_107
        value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_108, True)
        value_110 = local_t2p_l360_0fb3d2e78f_1
        value_111 = local_t2p_l359_4d42653e51_0
        value_112 = _Cell(value_111)
        def value_113(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef(state, capture0, _Cell(argument1))
            def clone():
                value_114 = capture0._value if not capture0._state else capture0.get()
                value_115 = _Cell(value_114)
                return value_113(value_115)
            return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_95a55fcfef), (state, capture0,))
        value_116 = value_113(value_112)
        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_110, value_116, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa"
    if not _by_value:
        local_t2p_l417_d86c330bbb_0 = local_t2p_l417_d86c330bbb_0._value if not local_t2p_l417_d86c330bbb_0._state else local_t2p_l417_d86c330bbb_0.get()
        local_t2p_l418_86f5d81ddc_1 = local_t2p_l418_86f5d81ddc_1._value if not local_t2p_l418_86f5d81ddc_1._state else local_t2p_l418_86f5d81ddc_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa, unit_51fda80c043a, unit_61a42b034eaa, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0c132bd0aa = True
    try:
        value_3 = local_t2p_l418_86f5d81ddc_1
        value_4 = local_t2p_l418_86f5d81ddc_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "fiber", True)
        local_t2p_l419_2e543eb58d_6 = value_6
        value_8 = local_t2p_l419_2e543eb58d_6
        value_9 = value_8.tag
        value_10 = value_9 == 0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l419_2e543eb58d_6
            value_13 = value_12.tag
            value_14 = value_13 == 1
            value_11 = value_14
        if value_11:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = value_16
        else:
            value_17 = local_t2p_l419_2e543eb58d_6
            local_t2p_l420_2323411c5e_17 = value_17
            value_19 = local_t2p_l420_2323411c5e_17
            value_20 = "dispose"
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
            local_t2p_l421_8683cd7679_22 = value_22
            value_24 = local_t2p_l420_2323411c5e_17
            value_25 = local_t2p_l421_8683cd7679_22
            value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
            local_t2p_l422_e0d8907585_26 = value_26
            value_28 = local_t2p_l422_e0d8907585_26
            value_29 = local_t2p_l420_2323411c5e_17
            value_30 = local_t2p_l421_8683cd7679_22
            value_31 = _Vector([], 0)
            local_t2p_l423_fc274b76e1_31 = _Cell(value_31)
            value_33 = local_t2p_l423_fc274b76e1_31
            value_34 = value_33
            value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_34, True)
            value_36 = value_35
            value_15 = value_36
        value_37 = value_15
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_37, True)
        value_39 = local_t2p_l418_86f5d81ddc_1
        value_40 = local_t2p_l417_d86c330bbb_0
        value_41 = _Cell(value_40)
        def value_42(capture0):
            def invoke(argument1):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f(state, capture0, _Cell(argument1))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _Cell(value_43)
                return value_42(value_44)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f), (state, capture0,))
        value_45 = value_42(value_41)
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_45, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235(state, local_t2p_l426_7af04a8f4d_0, local_t2p_l427_7597dba74e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235"
    if not _by_value:
        local_t2p_l426_7af04a8f4d_0 = local_t2p_l426_7af04a8f4d_0._value if not local_t2p_l426_7af04a8f4d_0._state else local_t2p_l426_7af04a8f4d_0.get()
        local_t2p_l427_7597dba74e_1 = local_t2p_l427_7597dba74e_1._value if not local_t2p_l427_7597dba74e_1._state else local_t2p_l427_7597dba74e_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235, unit_61a42b034eaa, unit_a28d0c353178, unit_a3f5c78ce292, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_505a5ec235 = True
    try:
        value_3 = local_t2p_l427_7597dba74e_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l427_7597dba74e_1
            value_7 = local_t2p_l426_7af04a8f4d_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e31f34eea7), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l427_7597dba74e_1
            value_15 = local_t2p_l426_7af04a8f4d_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a(state, local_t2p_l753_373fe7cb50_0, local_t2p_l754_13cbea76dc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a"
    if not _by_value:
        local_t2p_l753_373fe7cb50_0 = local_t2p_l753_373fe7cb50_0._value if not local_t2p_l753_373fe7cb50_0._state else local_t2p_l753_373fe7cb50_0.get()
        local_t2p_l754_13cbea76dc_1 = local_t2p_l754_13cbea76dc_1._value if not local_t2p_l754_13cbea76dc_1._state else local_t2p_l754_13cbea76dc_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a, unit_28da8ff7f522, unit_51fda80c043a, unit_5286cd2fb179, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_e as unit_28da8ff7f522
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a = True
    try:
        value_3 = local_t2p_l754_13cbea76dc_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "fiber", True)
        local_t2p_l755_ee96717f92_5 = value_5
        value_7 = local_t2p_l755_ee96717f92_5
        value_8 = value_7.tag
        value_9 = value_8 == 0
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l755_ee96717f92_5
            value_12 = value_11.tag
            value_13 = value_12 == 1
            value_10 = value_13
        if value_10:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_14 = value_15
        else:
            value_16 = local_t2p_l755_ee96717f92_5
            local_t2p_l756_af3588b420_16 = value_16
            value_18 = local_t2p_l756_af3588b420_16
            value_19 = "await"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
            local_t2p_l757_7ae637eae5_21 = value_21
            value_23 = local_t2p_l756_af3588b420_16
            value_24 = local_t2p_l757_7ae637eae5_21
            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
            local_t2p_l758_dbb6fcd482_25 = value_25
            value_27 = local_t2p_l758_dbb6fcd482_25
            value_28 = local_t2p_l756_af3588b420_16
            value_29 = local_t2p_l757_7ae637eae5_21
            value_30 = _Vector([], 0)
            local_t2p_l759_cb36c8a1f3_30 = _Cell(value_30)
            value_32 = local_t2p_l759_cb36c8a1f3_30
            value_33 = value_32
            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_33, True)
            value_35 = value_34
            local_t2p_l760_affd952862_35 = value_35
            value_37 = local_t2p_l760_affd952862_35
            value_38 = "catch"
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
            local_t2p_l761_f1fa3d661f_40 = value_40
            value_42 = local_t2p_l760_affd952862_35
            value_43 = local_t2p_l761_f1fa3d661f_40
            value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
            local_t2p_l762_958dc011ef_44 = value_44
            value_46 = local_t2p_l762_958dc011ef_44
            value_47 = local_t2p_l760_affd952862_35
            value_48 = local_t2p_l761_f1fa3d661f_40
            value_49 = local_t2p_l753_373fe7cb50_0
            value_50 = _Cell(value_49)
            def value_51(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_52 = capture0._value if not capture0._state else capture0.get()
                    value_53 = _Cell(value_52)
                    return value_51(value_53)
                return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_ed702905e4), (state, capture0,))
            value_54 = value_51(value_50)
            value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_54, True)
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_56], 1)
            local_t2p_l763_8a8c0ae1d2_57 = _Cell(value_57)
            value_59 = local_t2p_l763_8a8c0ae1d2_57
            value_60 = value_59
            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_60, True)
            value_62 = value_61
            local_t2p_l764_cc48d4c60a_62 = value_62
            value_64 = local_t2p_l764_cc48d4c60a_62
            value_65 = "finally"
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_66, True)
            local_t2p_l765_375e29e749_67 = value_67
            value_69 = local_t2p_l764_cc48d4c60a_62
            value_70 = local_t2p_l765_375e29e749_67
            value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_69, value_70, True)
            local_t2p_l766_b9767ceb6a_71 = value_71
            value_73 = local_t2p_l766_b9767ceb6a_71
            value_74 = local_t2p_l764_cc48d4c60a_62
            value_75 = local_t2p_l765_375e29e749_67
            value_76 = local_t2p_l753_373fe7cb50_0
            value_77 = _Cell(value_76)
            value_78 = local_t2p_l754_13cbea76dc_1
            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_78, True)
            value_80 = _Cell(value_79)
            def value_81(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_82 = capture0._value if not capture0._state else capture0.get()
                    value_83 = _Cell(value_82)
                    value_84 = capture1._value if not capture1._state else capture1.get()
                    value_85 = _storage._copy_e18b50ad06c684(value_84, True)
                    value_86 = _Cell(value_85)
                    return value_81(value_83, value_86)
                return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc), (state, capture0, capture1,))
            value_87 = value_81(value_77, value_80)
            value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_87, True)
            value_89 = _Cell(value_88)
            value_90 = _Vector([value_89], 1)
            local_t2p_l767_4e0b331f2b_90 = _Cell(value_90)
            value_92 = local_t2p_l767_4e0b331f2b_90
            value_93 = value_92
            value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_73, value_74, value_75, value_93, True)
            value_95 = value_94
            value_14 = value_95
        value_96 = value_14
        value_97 = local_t2p_l754_13cbea76dc_1
        value_98 = local_t2p_l753_373fe7cb50_0
        value_99 = _Cell(value_98)
        def value_100(capture0):
            def invoke(argument1):
                return unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932(state, capture0, _Cell(argument1))
            def clone():
                value_101 = capture0._value if not capture0._state else capture0.get()
                value_102 = _Cell(value_101)
                return value_100(value_102)
            return _Function(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932, invoke, clone, state._function_code(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932), (state, capture0,))
        value_103 = value_100(value_99)
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_97, value_103, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts__initi_519189bab5 = False
def fn_vendor_loader_src_config_entry_ts__initi_519189bab5(state) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts__initi_519189bab5"
    global _linked_fn_vendor_loader_src_config_entry_ts__initi_519189bab5, unit_2ba5cc3acfc5
    if not _linked_fn_vendor_loader_src_config_entry_ts__initi_519189bab5:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        _linked_fn_vendor_loader_src_config_entry_ts__initi_519189bab5 = True
    try:
        value_1 = unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts__initi_97f9e4df63(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
