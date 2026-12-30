# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440, unit_218395ffc2aa, unit_276400ce220d, unit_360b8c955253, unit_5f1acd6a945c, unit_8072cb8ae5db, unit_e95ef6fe38c5, unit_f5cfba8240aa
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_4 as unit_218395ffc2aa
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_9 as unit_360b8c955253
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_b as unit_e95ef6fe38c5
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_1 as unit_f5cfba8240aa
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440 = True
    try:
        value_1 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a(state)
            def clone():
                return value_2()
            return _Function(unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a, invoke, clone, state._function_code(unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "defaultFormatters", value_1, "defaultFormatters_1315", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b(state)
            def clone():
                return value_7()
            return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Logger", value_6, "Logger_2532", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf(state)
            def clone():
                return value_12()
            return _Function(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf, invoke, clone, state._function_code(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "c16", value_11, "c16_5572", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a(state)
            def clone():
                return value_17()
            return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "c256", value_16, "c256_5679", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8(state)
            def clone():
                return value_22()
            return _Function(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8, invoke, clone, state._function_code(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "LoggerService", value_21, "LoggerService_6553", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_5, value_10, value_15, value_20, value_25], 5)
        local_t2p_l32_adacdc6612_26 = _Cell(value_26)
        value_28 = local_t2p_l32_adacdc6612_26
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l42_cf6373f4d7_3 = local_t2p_l42_cf6373f4d7_3._value if not local_t2p_l42_cf6373f4d7_3._state else local_t2p_l42_cf6373f4d7_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0, unit_442f0345e603, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_a as unit_442f0345e603
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0 = True
    try:
        value_5 = local_t2p_l42_cf6373f4d7_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l39_f5e4bdac94_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l40_8779ef86a9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l42_cf6373f4d7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_442f0345e603.fn_vendor_cordis_src_logger_ts_t2p_fn_1369__46228e7b5d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae = False
def fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l206_5d7f623191_2 = local_t2p_l206_5d7f623191_2._value if not local_t2p_l206_5d7f623191_2._state else local_t2p_l206_5d7f623191_2.get()
        local_t2p_l207_f203ca8f52_3 = local_t2p_l207_f203ca8f52_3._value if not local_t2p_l207_f203ca8f52_3._state else local_t2p_l207_f203ca8f52_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae, unit_276400ce220d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cf188636877f, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "args", False, True)
        local_t2p_l208_22c452a454_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "format", True, True)
        local_t2p_l209_724b6680cc_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "oFormatter", False, True)
        local_t2p_l210_0f00f135c2_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "maxLength", False, True)
        local_t2p_l211_804722c2e7_11 = value_11
        value_13 = local_t2p_l208_22c452a454_5
        value_14 = local_t2p_l207_f203ca8f52_3
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "args", True)
        local_t2p_l212_c44a312e45_15 = value_15
        value_17 = local_t2p_l212_c44a312e45_15
        value_18 = "slice"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l213_82c75efeee_20 = value_20
        value_22 = local_t2p_l212_c44a312e45_15
        value_23 = local_t2p_l213_82c75efeee_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l214_0cab2ba1c0_24 = value_24
        value_26 = local_t2p_l214_0cab2ba1c0_24
        value_27 = local_t2p_l212_c44a312e45_15
        value_28 = local_t2p_l213_82c75efeee_20
        value_29 = _Vector([], 0)
        local_t2p_l215_d22d0faa12_29 = _Cell(value_29)
        value_31 = local_t2p_l215_d22d0faa12_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_32, True)
        value_34 = value_33
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_34, True)
        value_36 = local_t2p_l208_22c452a454_5
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = 0.0
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
        value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_39, True)
        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_40, value_41, True)
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
        if value_45:
            value_46 = local_t2p_l208_22c452a454_5
            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
            local_t2p_l216_8c17a7d239_47 = value_47
            value_49 = 0.0
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
            local_t2p_l217_b4ca42f6f8_50 = value_50
            value_52 = local_t2p_l208_22c452a454_5
            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
            value_54 = 0.0
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
            value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_53, value_55, True)
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "stack", True)
            local_t2p_l218_d0778f7314_57 = value_57
            value_59 = local_t2p_l218_d0778f7314_57
            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
            if value_60:
                value_62 = local_t2p_l218_d0778f7314_57
                value_61 = value_62
            else:
                value_63 = local_t2p_l208_22c452a454_5
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
                value_65 = 0.0
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_65,))
                value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_64, value_66, True)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "message", True)
                value_61 = value_68
            value_69 = value_61
            local_t2p_l219_02df5149c4_69 = value_69
            value_71 = local_t2p_l216_8c17a7d239_47
            value_72 = local_t2p_l217_b4ca42f6f8_50
            value_73 = local_t2p_l219_02df5149c4_69
            value_74 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_71, value_72, value_73, True, True)
            value_75 = local_t2p_l219_02df5149c4_69
            value_76 = value_75
            value_77 = value_76
            value_78 = local_t2p_l208_22c452a454_5
            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
            local_t2p_l220_e44eb8cb0e_79 = value_79
            value_81 = local_t2p_l220_e44eb8cb0e_79
            value_82 = "unshift"
            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
            value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_81, value_83, True)
            local_t2p_l221_d6c300ab65_84 = value_84
            value_86 = local_t2p_l220_e44eb8cb0e_79
            value_87 = local_t2p_l221_d6c300ab65_84
            value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_86, value_87, True)
            local_t2p_l222_6f0d581dde_88 = value_88
            value_90 = local_t2p_l222_6f0d581dde_88
            value_91 = local_t2p_l220_e44eb8cb0e_79
            value_92 = local_t2p_l221_d6c300ab65_84
            value_93 = "%s"
            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
            value_95 = _Cell(value_94)
            value_96 = _Vector([value_95], 1)
            local_t2p_l223_5ab93ccfa9_96 = _Cell(value_96)
            value_98 = local_t2p_l223_5ab93ccfa9_96
            value_99 = value_98
            value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_90, value_91, value_92, value_99, True)
            value_101 = value_100
        else:
            value_102 = local_t2p_l208_22c452a454_5
            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
            value_104 = 0.0
            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_104,))
            value_106 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_103, value_105, True)
            value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_106, True)
            value_108 = value_107
            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
            value_110 = "string"
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
            value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_109, value_111, True)
            value_113 = not (value_112)
            value_114 = value_113
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
            value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_115, True)
            if value_116:
                value_117 = local_t2p_l208_22c452a454_5
                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
                local_t2p_l224_cf6aece5de_118 = value_118
                value_120 = local_t2p_l224_cf6aece5de_118
                value_121 = "unshift"
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                value_123 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_120, value_122, True)
                local_t2p_l225_a8efe57cb0_123 = value_123
                value_125 = local_t2p_l224_cf6aece5de_118
                value_126 = local_t2p_l225_a8efe57cb0_123
                value_127 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_125, value_126, True)
                local_t2p_l226_6c9e9c148d_127 = value_127
                value_129 = local_t2p_l226_6c9e9c148d_127
                value_130 = local_t2p_l224_cf6aece5de_118
                value_131 = local_t2p_l225_a8efe57cb0_123
                value_132 = "%o"
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                value_134 = _Cell(value_133)
                value_135 = _Vector([value_134], 1)
                local_t2p_l227_2d4d13c241_135 = _Cell(value_135)
                value_137 = local_t2p_l227_2d4d13c241_135
                value_138 = value_137
                value_139 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_129, value_130, value_131, value_138, True)
                value_140 = value_139
            else:
                pass
        value_141 = local_t2p_l209_724b6680cc_7
        value_142 = local_t2p_l208_22c452a454_5
        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142, True)
        local_t2p_l228_6a7fb1bc94_143 = value_143
        value_145 = local_t2p_l228_6a7fb1bc94_143
        value_146 = "shift"
        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
        value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_145, value_147, True)
        local_t2p_l229_5aaa784563_148 = value_148
        value_150 = local_t2p_l228_6a7fb1bc94_143
        value_151 = local_t2p_l229_5aaa784563_148
        value_152 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_150, value_151, True)
        local_t2p_l230_8e22a7c75d_152 = value_152
        value_154 = local_t2p_l230_8e22a7c75d_152
        value_155 = local_t2p_l228_6a7fb1bc94_143
        value_156 = local_t2p_l229_5aaa784563_148
        value_157 = _Vector([], 0)
        local_t2p_l231_a364d5672e_157 = _Cell(value_157)
        value_159 = local_t2p_l231_a364d5672e_157
        value_160 = value_159
        value_161 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_154, value_155, value_156, value_160, True)
        value_162 = value_161
        value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_141, value_162, True)
        value_164 = local_t2p_l209_724b6680cc_7
        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
        local_t2p_l232_30d45adcf1_165 = value_165
        value_167 = local_t2p_l232_30d45adcf1_165
        value_168 = "replace"
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
        value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_167, value_169, True)
        local_t2p_l233_e0ea624ee3_170 = value_170
        value_172 = local_t2p_l232_30d45adcf1_165
        value_173 = local_t2p_l233_e0ea624ee3_170
        value_174 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_172, value_173, True)
        local_t2p_l234_99f8724dff_174 = value_174
        value_176 = local_t2p_l234_99f8724dff_174
        value_177 = local_t2p_l232_30d45adcf1_165
        value_178 = local_t2p_l233_e0ea624ee3_170
        value_179 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/%([a-zA-Z%])/g", True)
        value_180 = _Cell(value_179)
        value_181 = local_t2p_l204_5d2babe075_0
        value_182 = _Cell(value_181)
        value_183 = local_t2p_l206_5d7f623191_2
        value_184 = _Cell(value_183)
        value_185 = local_t2p_l207_f203ca8f52_3
        value_186 = _Cell(value_185)
        value_187 = local_t2p_l208_22c452a454_5
        value_188 = _Cell(value_187)
        def value_189(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_190 = capture0._value if not capture0._state else capture0.get()
                value_191 = _Cell(value_190)
                value_192 = capture1._value if not capture1._state else capture1.get()
                value_193 = _storage._copy_e18b50ad06c684(value_192, True)
                value_194 = _Cell(value_193)
                value_195 = capture2._value if not capture2._state else capture2.get()
                value_196 = _storage._copy_e18b50ad06c684(value_195, True)
                value_197 = _Cell(value_196)
                value_198 = capture3._value if not capture3._state else capture3.get()
                value_199 = _Cell(value_198)
                return value_189(value_191, value_194, value_197, value_199)
            return _Function(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d, invoke, clone, state._function_code(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d), (state, capture0, capture1, capture2, capture3,))
        value_200 = value_189(value_182, value_184, value_186, value_188)
        value_201 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_200, True)
        value_202 = _Cell(value_201)
        value_203 = _Vector([value_180, value_202], 2)
        local_t2p_l235_26c22d455c_203 = _Cell(value_203)
        value_205 = local_t2p_l235_26c22d455c_203
        value_206 = value_205
        value_207 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_176, value_177, value_178, value_206, True)
        value_208 = value_207
        local_t2p_l236_fe30b3e5b5_208 = value_208
        value_210 = local_t2p_l209_724b6680cc_7
        value_211 = local_t2p_l236_fe30b3e5b5_208
        value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_210, value_211, True)
        value_213 = local_t2p_l236_fe30b3e5b5_208
        value_214 = value_213
        value_215 = value_214
        value_216 = local_t2p_l210_0f00f135c2_9
        value_217 = local_t2p_l206_5d7f623191_2
        value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_217, "formatters", True)
        local_t2p_l237_c486ecb3d7_218 = value_218
        value_220 = local_t2p_l237_c486ecb3d7_218
        value_221 = value_220.tag
        value_222 = value_221 == 0
        value_223 = value_222
        if not value_222:
            value_224 = local_t2p_l237_c486ecb3d7_218
            value_225 = value_224.tag
            value_226 = value_225 == 1
            value_223 = value_226
        if value_223:
            value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_227 = value_228
        else:
            value_229 = local_t2p_l237_c486ecb3d7_218
            value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_229, "o", True)
            value_227 = value_230
        value_231 = value_227
        local_t2p_l238_82cc8a8f4f_231 = value_231
        value_233 = local_t2p_l238_82cc8a8f4f_231
        value_234 = value_233.tag
        value_235 = value_234 == 0
        value_236 = value_235
        if not value_235:
            value_237 = local_t2p_l238_82cc8a8f4f_231
            value_238 = value_237.tag
            value_239 = value_238 == 1
            value_236 = value_239
        if value_236:
            value_241 = state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9
            value_241 = value_241._value if not value_241._state else value_241.get()
            value_242 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_241, "defaultFormatters", True)
            value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_242, "o", True)
            value_240 = value_243
        else:
            value_244 = local_t2p_l238_82cc8a8f4f_231
            value_240 = value_244
        value_245 = value_240
        value_246 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_216, value_245, True)
        value_247 = local_t2p_l208_22c452a454_5
        value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247, True)
        value_249 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_248, True)
        local_t2p_l239_4a1fc9c484_249 = value_249
        value_251 = local_t2p_l239_4a1fc9c484_249
        value_252 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_251, 0.0, True)
        local_t2p_l240_b2de68daa3_252 = value_252
        value_254 = None
        try:
            try:
                while True:
                    value_256 = local_t2p_l240_b2de68daa3_252
                    value_257 = value_256 >= 0.0
                    value_258 = value_257
                    if not value_258:
                        break
                    try:
                        def value_259():
                            nonlocal local_t2p_l204_5d2babe075_0, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, local_t2p_l240_b2de68daa3_252
                            value_260 = local_t2p_l239_4a1fc9c484_249
                            value_261 = local_t2p_l240_b2de68daa3_252
                            value_262 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_260, value_261, True)
                            local_t2p_l241_ea025e53d8_262 = _Cell(value_262)
                            value_264 = local_t2p_l241_ea025e53d8_262._value if not local_t2p_l241_ea025e53d8_262._state else local_t2p_l241_ea025e53d8_262.get()
                            value_265 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_264, True)
                            value_266 = value_265
                            value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
                            value_268 = "object"
                            value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                            value_270 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_267, value_269, True)
                            value_271 = value_270
                            value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_271,))
                            local_t2p_l242_b6edf2537f_272 = value_272
                            value_274 = local_t2p_l242_b6edf2537f_272
                            value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_274, True)
                            if value_275:
                                value_277 = local_t2p_l241_ea025e53d8_262._value if not local_t2p_l241_ea025e53d8_262._state else local_t2p_l241_ea025e53d8_262.get()
                                value_276 = value_277
                            else:
                                value_278 = local_t2p_l242_b6edf2537f_272
                                value_276 = value_278
                            value_279 = value_276
                            value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_279, True)
                            if value_280:
                                value_281 = local_t2p_l210_0f00f135c2_9
                                value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281, True)
                                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_284 = local_t2p_l241_ea025e53d8_262._value if not local_t2p_l241_ea025e53d8_262._state else local_t2p_l241_ea025e53d8_262.get()
                                value_285 = _Cell(value_284)
                                value_286 = local_t2p_l206_5d7f623191_2
                                value_287 = _Cell(value_286)
                                value_288 = local_t2p_l207_f203ca8f52_3
                                value_289 = _Cell(value_288)
                                value_290 = _Vector([value_285, value_287, value_289], 3)
                                local_t2p_l243_ca8ea9adc4_290 = _Cell(value_290)
                                value_292 = local_t2p_l243_ca8ea9adc4_290
                                value_293 = value_292
                                value_294 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_282, value_283, value_293, "oFormatter", True, True)
                                local_t2p_l244_a1c0e986e2_294 = value_294
                                value_296 = local_t2p_l244_a1c0e986e2_294
                                local_t2p_l241_ea025e53d8_262._value = value_296
                                local_t2p_l241_ea025e53d8_262._state = 0
                                value_297 = local_t2p_l244_a1c0e986e2_294
                                value_298 = value_297
                                value_299 = value_298
                            else:
                                pass
                            value_300 = local_t2p_l209_724b6680cc_7
                            value_301 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_300, "format", True)
                            local_t2p_l245_2dbae27358_301 = value_301
                            value_303 = local_t2p_l245_2dbae27358_301
                            value_304 = " "
                            value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                            value_306 = local_t2p_l241_ea025e53d8_262._value if not local_t2p_l241_ea025e53d8_262._state else local_t2p_l241_ea025e53d8_262.get()
                            value_307 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_305, value_306, True)
                            value_308 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_303, value_307, True)
                            local_t2p_l246_0cb76d6b74_308 = value_308
                            value_310 = local_t2p_l209_724b6680cc_7
                            value_311 = local_t2p_l246_0cb76d6b74_308
                            value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_310, value_311, True)
                            value_313 = local_t2p_l246_0cb76d6b74_308
                            value_314 = value_313
                            value_315 = value_314
                            value_316 = value_315
                        value_259()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_317():
                            nonlocal local_t2p_l204_5d2babe075_0, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, local_t2p_l240_b2de68daa3_252
                            value_318 = local_t2p_l239_4a1fc9c484_249
                            value_319 = local_t2p_l240_b2de68daa3_252
                            value_320 = value_319 + 1.0
                            value_321 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_318, value_320, True)
                            local_t2p_l240_b2de68daa3_252 = value_321
                        value_317()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_255:
                if value_255.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l247_8ba40fafca_321 = _Cell(value_255.value)
                    value_323 = None
                    try:
                        try:
                            def value_325():
                                nonlocal local_t2p_l204_5d2babe075_0, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, local_t2p_l240_b2de68daa3_252
                                value_326 = local_t2p_l239_4a1fc9c484_249
                                value_327 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_326, True)
                            value_325()
                        except _Thrown as value_324:
                            if value_324.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l248_babe08786a_327 = _Cell(value_324.value)
                            else:
                                raise
                    except BaseException as value_324:
                        value_323 = value_324
                    if not isinstance(value_323, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_323):
                                pass
                        except BaseException as value_324:
                            value_323 = value_324
                    if value_323 is not None:
                        raise value_323
                    value_329 = local_t2p_l247_8ba40fafca_321._value if not local_t2p_l247_8ba40fafca_321._state else local_t2p_l247_8ba40fafca_321.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_329, True)
                else:
                    raise
        except BaseException as value_255:
            value_254 = value_255
        if not isinstance(value_254, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_254):
                    value_330 = local_t2p_l239_4a1fc9c484_249
                    value_331 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_330, True)
            except BaseException as value_255:
                value_254 = value_255
        if value_254 is not None:
            raise value_254
        value_332 = local_t2p_l206_5d7f623191_2
        value_333 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_332, True)
        local_t2p_l249_fdaedc4341_333 = value_333
        value_335 = local_t2p_l211_804722c2e7_11
        value_336 = local_t2p_l249_fdaedc4341_333
        value_337 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_336, "maxLength", True)
        local_t2p_l250_56655f14ae_337 = value_337
        value_339 = local_t2p_l250_56655f14ae_337
        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_341 = _storage._equal_e18b50ad06c684(value_339, value_340)
        if value_341:
            value_343 = 10240.0
            value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_343,))
            value_342 = value_344
        else:
            value_345 = local_t2p_l250_56655f14ae_337
            value_342 = value_345
        value_346 = value_342
        value_347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_335, value_346, True)
        value_348 = local_t2p_l209_724b6680cc_7
        value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_348, True)
        local_t2p_l251_ee109d0e5e_349 = value_349
        value_351 = local_t2p_l251_ee109d0e5e_349
        value_352 = "split"
        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_352,))
        value_354 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_351, value_353, True)
        local_t2p_l252_8ef0626be3_354 = value_354
        value_356 = local_t2p_l251_ee109d0e5e_349
        value_357 = local_t2p_l252_8ef0626be3_354
        value_358 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_356, value_357, True)
        local_t2p_l253_976a7ba71d_358 = value_358
        value_360 = local_t2p_l253_976a7ba71d_358
        value_361 = local_t2p_l251_ee109d0e5e_349
        value_362 = local_t2p_l252_8ef0626be3_354
        value_363 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/\\r?\\n/g", True)
        value_364 = _Cell(value_363)
        value_365 = _Vector([value_364], 1)
        local_t2p_l254_9eb1c5a67d_365 = _Cell(value_365)
        value_367 = local_t2p_l254_9eb1c5a67d_365
        value_368 = value_367
        value_369 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_360, value_361, value_362, value_368, True)
        value_370 = value_369
        local_t2p_l255_f3b5395029_370 = value_370
        value_372 = local_t2p_l255_f3b5395029_370
        value_373 = "map"
        value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
        value_375 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_372, value_374, True)
        local_t2p_l256_f6bd75e590_375 = value_375
        value_377 = local_t2p_l255_f3b5395029_370
        value_378 = local_t2p_l256_f6bd75e590_375
        value_379 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_377, value_378, True)
        local_t2p_l257_5f50f1db47_379 = value_379
        value_381 = local_t2p_l257_5f50f1db47_379
        value_382 = local_t2p_l255_f3b5395029_370
        value_383 = local_t2p_l256_f6bd75e590_375
        value_384 = local_t2p_l204_5d2babe075_0
        value_385 = _Cell(value_384)
        value_386 = local_t2p_l211_804722c2e7_11
        value_387 = _Cell(value_386)
        def value_388(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_389 = capture0._value if not capture0._state else capture0.get()
                value_390 = _Cell(value_389)
                value_391 = capture1._value if not capture1._state else capture1.get()
                value_392 = _Cell(value_391)
                return value_388(value_390, value_392)
            return _Function(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813, invoke, clone, state._function_code(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813), (state, capture0, capture1,))
        value_393 = value_388(value_385, value_387)
        value_394 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_393, True)
        value_395 = _Cell(value_394)
        value_396 = _Vector([value_395], 1)
        local_t2p_l258_e93f55970c_396 = _Cell(value_396)
        value_398 = local_t2p_l258_e93f55970c_396
        value_399 = value_398
        value_400 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_381, value_382, value_383, value_399, True)
        value_401 = value_400
        local_t2p_l259_a965fa378c_401 = value_401
        value_403 = local_t2p_l259_a965fa378c_401
        value_404 = "join"
        value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
        value_406 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_403, value_405, True)
        local_t2p_l260_14554628c3_406 = value_406
        value_408 = local_t2p_l259_a965fa378c_401
        value_409 = local_t2p_l260_14554628c3_406
        value_410 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_408, value_409, True)
        local_t2p_l261_2cf8e99793_410 = value_410
        value_412 = local_t2p_l261_2cf8e99793_410
        value_413 = local_t2p_l259_a965fa378c_401
        value_414 = local_t2p_l260_14554628c3_406
        value_415 = "\n"
        value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_415,))
        value_417 = _Cell(value_416)
        value_418 = _Vector([value_417], 1)
        local_t2p_l262_1a84a42345_418 = _Cell(value_418)
        value_420 = local_t2p_l262_1a84a42345_418
        value_421 = value_420
        value_422 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_412, value_413, value_414, value_421, True)
        value_423 = value_422
        raise _Return(value_423)
        value_424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_424)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a = False
def fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a(state, local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a"
    if not _by_value:
        local_t2p_l348_5ae7dcd2e8_0 = local_t2p_l348_5ae7dcd2e8_0._value if not local_t2p_l348_5ae7dcd2e8_0._state else local_t2p_l348_5ae7dcd2e8_0.get()
        local_t2p_l349_5e2d6d5316_1 = local_t2p_l349_5e2d6d5316_1._value if not local_t2p_l349_5e2d6d5316_1._state else local_t2p_l349_5e2d6d5316_1.get()
        local_t2p_l350_8dda48208b_2 = local_t2p_l350_8dda48208b_2._value if not local_t2p_l350_8dda48208b_2._state else local_t2p_l350_8dda48208b_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a, unit_51fda80c043a, unit_ebcdcb486816
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_2 as unit_ebcdcb486816
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a = True
    try:
        value_4 = local_t2p_l348_5ae7dcd2e8_0
        value_5 = local_t2p_l349_5e2d6d5316_1
        value_6 = local_t2p_l350_8dda48208b_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l350_8dda48208b_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_method_4_c9e164cd0c(state, value_4, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc = False
def fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc(state, local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, local_t2p_l478_ae37251f97_2, local_t2p_l479_05409d6a8c_3, local_t2p_l480_3616a0eccc_4, local_t2p_l481_b96326ab50_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc"
    if not _by_value:
        local_t2p_l476_ffeb3cef7b_0 = local_t2p_l476_ffeb3cef7b_0._value if not local_t2p_l476_ffeb3cef7b_0._state else local_t2p_l476_ffeb3cef7b_0.get()
        local_t2p_l477_c38470c0d3_1 = local_t2p_l477_c38470c0d3_1._value if not local_t2p_l477_c38470c0d3_1._state else local_t2p_l477_c38470c0d3_1.get()
        local_t2p_l478_ae37251f97_2 = local_t2p_l478_ae37251f97_2._value if not local_t2p_l478_ae37251f97_2._state else local_t2p_l478_ae37251f97_2.get()
        local_t2p_l479_05409d6a8c_3 = local_t2p_l479_05409d6a8c_3._value if not local_t2p_l479_05409d6a8c_3._state else local_t2p_l479_05409d6a8c_3.get()
        local_t2p_l480_3616a0eccc_4 = local_t2p_l480_3616a0eccc_4._value if not local_t2p_l480_3616a0eccc_4._state else local_t2p_l480_3616a0eccc_4.get()
        local_t2p_l481_b96326ab50_5 = local_t2p_l481_b96326ab50_5._value if not local_t2p_l481_b96326ab50_5._state else local_t2p_l481_b96326ab50_5.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc, unit_51fda80c043a, unit_c54183645c97
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_3 as unit_c54183645c97
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc = True
    try:
        value_7 = local_t2p_l476_ffeb3cef7b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l477_c38470c0d3_1
        value_10 = local_t2p_l481_b96326ab50_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l478_ae37251f97_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l479_05409d6a8c_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l480_3616a0eccc_4
        value_17 = local_t2p_l481_b96326ab50_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_17, 0.0, True)
        value_19 = unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_fn_8506__c5dbe15be4(state, value_8, value_9, value_11, value_13, value_15, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value
