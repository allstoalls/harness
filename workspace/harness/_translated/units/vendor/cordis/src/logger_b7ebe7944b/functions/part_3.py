# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_8745210ca1 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_e_8745210ca1(state) -> None:
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_e_8745210ca1"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_8745210ca1, unit_276400ce220d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_8745210ca1:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_8745210ca1 = True
    try:
        value_1 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1486__341750f080 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_1486__341750f080(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_1486__341750f080"
    if not _by_value:
        local_t2p_l72_8a8b358134_3 = local_t2p_l72_8a8b358134_3._value if not local_t2p_l72_8a8b358134_3._state else local_t2p_l72_8a8b358134_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1486__341750f080, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1486__341750f080:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1486__341750f080 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l72_8a8b358134_3
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l73_0c46b7f83c_9 = _Cell(value_9)
        value_11 = local_t2p_l73_0c46b7f83c_9
        value_12 = value_11
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_12, "Number", True, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d = False
def fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d(state, local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1, local_t2p_l268_7121389634_2, local_t2p_l269_2fffba3d24_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d"
    if not _by_value:
        local_t2p_l266_fee92970db_0 = local_t2p_l266_fee92970db_0._value if not local_t2p_l266_fee92970db_0._state else local_t2p_l266_fee92970db_0.get()
        local_t2p_l267_652bd99482_1 = local_t2p_l267_652bd99482_1._value if not local_t2p_l267_652bd99482_1._state else local_t2p_l267_652bd99482_1.get()
        local_t2p_l269_2fffba3d24_3 = local_t2p_l269_2fffba3d24_3._value if not local_t2p_l269_2fffba3d24_3._state else local_t2p_l269_2fffba3d24_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d, unit_51fda80c043a, unit_cf188636877f
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d = True
    try:
        value_5 = local_t2p_l267_652bd99482_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l269_2fffba3d24_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l266_fee92970db_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l269_2fffba3d24_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_cf188636877f.fn_vendor_cordis_src_logger_ts_isAggregateE_3646d2f5ed(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7864__a7b71c2e2e = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_7864__a7b71c2e2e(state, local_t2p_l392_0156687b58_0, local_t2p_l393_684f42a4bb_1, local_t2p_l394_ee865972b1_2, local_t2p_l395_a63f6b0a08_3, local_t2p_l396_9ca710b6bd_4, local_t2p_l397_42544d1d8d_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_7864__a7b71c2e2e"
    if not _by_value:
        local_t2p_l393_684f42a4bb_1 = local_t2p_l393_684f42a4bb_1._value if not local_t2p_l393_684f42a4bb_1._state else local_t2p_l393_684f42a4bb_1.get()
        local_t2p_l394_ee865972b1_2 = local_t2p_l394_ee865972b1_2._value if not local_t2p_l394_ee865972b1_2._state else local_t2p_l394_ee865972b1_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7864__a7b71c2e2e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7864__a7b71c2e2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7864__a7b71c2e2e = True
    try:
        value_7 = local_t2p_l393_684f42a4bb_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "exporters", True)
        local_t2p_l398_6356d2a8f4_8 = value_8
        value_10 = local_t2p_l398_6356d2a8f4_8
        value_11 = "delete"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l399_3667e9a70a_13 = value_13
        value_15 = local_t2p_l398_6356d2a8f4_8
        value_16 = local_t2p_l399_3667e9a70a_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l400_502dc902b0_17 = value_17
        value_19 = local_t2p_l400_502dc902b0_17
        value_20 = local_t2p_l398_6356d2a8f4_8
        value_21 = local_t2p_l399_3667e9a70a_13
        value_22 = local_t2p_l394_ee865972b1_2
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l401_708029a851_25 = _Cell(value_25)
        value_27 = local_t2p_l401_708029a851_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_2705e48dc5 = False
def fn_vendor_cordis_src_logger_ts_t2p_method_7_2705e48dc5(state, local_t2p_l441_8510a59661_0, local_t2p_l442_981916214f_1, local_t2p_l443_7cdff1acde_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_method_7_2705e48dc5"
    if not _by_value:
        local_t2p_l442_981916214f_1 = local_t2p_l442_981916214f_1._value if not local_t2p_l442_981916214f_1._state else local_t2p_l442_981916214f_1.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_2705e48dc5, unit_129ce135bd01, unit_232313f05355, unit_276400ce220d, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_2705e48dc5:
        from harness._translated.units.vendor.cordis.src import service_63c5c67b13 as unit_129ce135bd01
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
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
        _linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_2705e48dc5 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "caller", False, True)
        local_t2p_l444_0c7325cf67_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "config", False, True)
        local_t2p_l445_8af2c7bced_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fiber", False, True)
        local_t2p_l446_a340583acc_8 = value_8
        value_10 = local_t2p_l444_0c7325cf67_4
        value_11 = local_t2p_l442_981916214f_1
        value_12 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_12, "symbols", "symbols", True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "caller", True)
        value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_15, True)
        value_17 = local_t2p_l445_8af2c7bced_6
        value_18 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_18, "Service", "Service", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "prototype", True)
        value_21 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_21, "Service", "Service", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "resolveIntercept", True)
        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_23, True)
        local_t2p_l447_55e12650b7_24 = value_24
        value_26 = local_t2p_l447_55e12650b7_24
        value_27 = "call"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
        local_t2p_l448_5962b1b3fa_29 = value_29
        value_31 = local_t2p_l447_55e12650b7_24
        value_32 = local_t2p_l448_5962b1b3fa_29
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
        local_t2p_l449_a4336b834a_33 = value_33
        value_35 = local_t2p_l449_a4336b834a_33
        value_36 = local_t2p_l447_55e12650b7_24
        value_37 = local_t2p_l448_5962b1b3fa_29
        value_38 = local_t2p_l442_981916214f_1
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_39], 1)
        local_t2p_l450_ac16e4845a_40 = _Cell(value_40)
        value_42 = local_t2p_l450_ac16e4845a_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_43, True)
        value_45 = value_44
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_45, True)
        value_47 = local_t2p_l446_a340583acc_8
        value_48 = local_t2p_l444_0c7325cf67_4
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        local_t2p_l451_be64301109_49 = value_49
        value_51 = local_t2p_l451_be64301109_49
        value_52 = value_51.tag
        value_53 = value_52 == 0
        value_54 = value_53
        if not value_53:
            value_55 = local_t2p_l451_be64301109_49
            value_56 = value_55.tag
            value_57 = value_56 == 1
            value_54 = value_57
        if value_54:
            value_59 = local_t2p_l442_981916214f_1
            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "ctx", True)
            value_58 = value_60
        else:
            value_61 = local_t2p_l451_be64301109_49
            value_58 = value_61
        value_62 = value_58
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "fiber", True)
        value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_63, True)
        value_65 = local_t2p_l443_7cdff1acde_2._value if not local_t2p_l443_7cdff1acde_2._state else local_t2p_l443_7cdff1acde_2.get()
        local_t2p_l452_bb5b1c697e_65 = value_65
        value_67 = local_t2p_l452_bb5b1c697e_65
        value_68 = value_67.tag
        value_69 = value_68 == 0
        value_70 = value_69
        if not value_69:
            value_71 = local_t2p_l452_bb5b1c697e_65
            value_72 = value_71.tag
            value_73 = value_72 == 1
            value_70 = value_73
        if value_70:
            value_75 = local_t2p_l445_8af2c7bced_6
            value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "name", True)
            local_t2p_l453_89415d9cf4_77 = value_77
            value_79 = local_t2p_l453_89415d9cf4_77
            local_t2p_l443_7cdff1acde_2._value = value_79
            local_t2p_l443_7cdff1acde_2._state = 0
            value_80 = local_t2p_l453_89415d9cf4_77
            value_81 = value_80
            value_74 = value_81
        else:
            value_82 = local_t2p_l452_bb5b1c697e_65
            value_74 = value_82
        value_83 = value_74
        value_84 = value_83
        value_85 = local_t2p_l443_7cdff1acde_2._value if not local_t2p_l443_7cdff1acde_2._state else local_t2p_l443_7cdff1acde_2.get()
        local_t2p_l454_5c168e2a85_85 = value_85
        value_87 = local_t2p_l454_5c168e2a85_85
        value_88 = value_87.tag
        value_89 = value_88 == 0
        value_90 = value_89
        if not value_89:
            value_91 = local_t2p_l454_5c168e2a85_85
            value_92 = value_91.tag
            value_93 = value_92 == 1
            value_90 = value_93
        if value_90:
            value_95 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
            value_95 = value_95._value if not value_95._state else value_95.get()
            value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_95, "hyphenate", "hyphenate", True)
            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_98 = local_t2p_l446_a340583acc_8
            value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
            value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "name", True)
            value_101 = _Cell(value_100)
            value_102 = _Vector([value_101], 1)
            local_t2p_l455_0676711305_102 = _Cell(value_102)
            value_104 = local_t2p_l455_0676711305_102
            value_105 = value_104
            value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_96, value_97, value_105, "hyphenate", True, True)
            local_t2p_l456_b9221b7e47_106 = value_106
            value_108 = local_t2p_l456_b9221b7e47_106
            local_t2p_l443_7cdff1acde_2._value = value_108
            local_t2p_l443_7cdff1acde_2._state = 0
            value_109 = local_t2p_l456_b9221b7e47_106
            value_110 = value_109
            value_94 = value_110
        else:
            value_111 = local_t2p_l454_5c168e2a85_85
            value_94 = value_111
        value_112 = value_94
        value_113 = value_112
        value_114 = state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6
        value_114 = value_114._value if not value_114._state else value_114.get()
        value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_114, "Logger", True)
        value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l457_5c93c63624_116 = value_116
        value_118 = local_t2p_l457_5c93c63624_116
        value_119 = local_t2p_l443_7cdff1acde_2._value if not local_t2p_l443_7cdff1acde_2._state else local_t2p_l443_7cdff1acde_2.get()
        value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_118, "name", value_119, True)
        value_121 = local_t2p_l457_5c93c63624_116
        value_122 = local_t2p_l445_8af2c7bced_6
        value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122, True)
        value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_123, "level", True)
        value_125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_121, "level", value_124, True)
        value_126 = local_t2p_l457_5c93c63624_116
        value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l458_738c2d6f83_127 = value_127
        value_129 = local_t2p_l458_738c2d6f83_127
        value_130 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakRef", True, True)
        value_131 = local_t2p_l446_a340583acc_8
        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
        value_133 = _Cell(value_132)
        value_134 = _Vector([value_133], 1)
        local_t2p_l459_f025a8fe43_134 = _Cell(value_134)
        value_136 = local_t2p_l459_f025a8fe43_134
        value_137 = value_136
        value_138 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_130, value_137, True)
        value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_129, "fiber", value_138, True)
        value_140 = local_t2p_l458_738c2d6f83_127
        value_141 = value_140
        value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_126, "meta", value_141, True)
        value_143 = local_t2p_l457_5c93c63624_116
        value_144 = value_143
        value_145 = _Cell(value_144)
        value_146 = local_t2p_l442_981916214f_1
        value_147 = _Cell(value_146)
        value_148 = _Vector([value_145, value_147], 2)
        local_t2p_l460_9b507ad7c4_148 = _Cell(value_148)
        value_150 = local_t2p_l460_9b507ad7c4_148
        value_151 = value_150
        value_152 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_115, value_151, True)
        return value_152
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_153
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_8506__c5dbe15be4 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_8506__c5dbe15be4(state, local_t2p_l464_06b95a23fa_0, local_t2p_l465_674f3ec0aa_1, local_t2p_l466_b2a921a891_2, local_t2p_l467_77efe3b9a4_3, local_t2p_l468_2160f67ed6_4, local_t2p_l469_aa49a37ac2_5, local_t2p_l470_0dc2b312c2_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_8506__c5dbe15be4"
    if not _by_value:
        local_t2p_l465_674f3ec0aa_1 = local_t2p_l465_674f3ec0aa_1._value if not local_t2p_l465_674f3ec0aa_1._state else local_t2p_l465_674f3ec0aa_1.get()
        local_t2p_l469_aa49a37ac2_5 = local_t2p_l469_aa49a37ac2_5._value if not local_t2p_l469_aa49a37ac2_5._state else local_t2p_l469_aa49a37ac2_5.get()
        local_t2p_l470_0dc2b312c2_6 = local_t2p_l470_0dc2b312c2_6._value if not local_t2p_l470_0dc2b312c2_6._state else local_t2p_l470_0dc2b312c2_6.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_8506__c5dbe15be4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_8506__c5dbe15be4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_8506__c5dbe15be4 = True
    try:
        value_8 = local_t2p_l469_aa49a37ac2_5
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _Vector([], 0)
        local_t2p_l471_c83676c4ec_10 = _Cell(value_10)
        value_12 = local_t2p_l471_c83676c4ec_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_13, "", False, True)
        local_t2p_l472_0e053d156a_14 = value_14
        value_16 = local_t2p_l472_0e053d156a_14
        value_17 = local_t2p_l465_674f3ec0aa_1
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_19, True)
        local_t2p_l473_c953517ffb_20 = value_20
        value_22 = local_t2p_l472_0e053d156a_14
        value_23 = local_t2p_l473_c953517ffb_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l474_1c07885d0b_24 = value_24
        value_26 = local_t2p_l474_1c07885d0b_24
        value_27 = local_t2p_l472_0e053d156a_14
        value_28 = local_t2p_l473_c953517ffb_20
        value_29 = _Vector([], 0)
        local_t2p_l475_7e914a0058_29 = _Cell(value_29)
        value_31 = local_t2p_l475_7e914a0058_29
        value_32 = local_t2p_l470_0dc2b312c2_6
        value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_31, value_32, True)
        value_34 = local_t2p_l475_7e914a0058_29
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_35, True)
        value_37 = value_36
        return value_37
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7171__e49020f99b = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_7171__e49020f99b(state, local_t2p_l482_951451dd01_0, local_t2p_l483_22f2ebc3d5_1, local_t2p_l484_6f79ce13b2_2, local_t2p_l485_5c45851d91_3, local_t2p_l486_cac44bebe9_4, local_t2p_l487_b0a398fc1c_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_7171__e49020f99b"
    if not _by_value:
        local_t2p_l483_22f2ebc3d5_1 = local_t2p_l483_22f2ebc3d5_1._value if not local_t2p_l483_22f2ebc3d5_1._state else local_t2p_l483_22f2ebc3d5_1.get()
        local_t2p_l487_b0a398fc1c_5 = local_t2p_l487_b0a398fc1c_5._value if not local_t2p_l487_b0a398fc1c_5._state else local_t2p_l487_b0a398fc1c_5.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7171__e49020f99b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7171__e49020f99b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7171__e49020f99b = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "overflow", False, True)
        local_t2p_l488_78b76163f2_7 = value_7
        value_9 = local_t2p_l483_22f2ebc3d5_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "buffer", True)
        local_t2p_l489_42336b02b8_11 = value_11
        value_13 = local_t2p_l489_42336b02b8_11
        value_14 = "push"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l490_58e23165ad_16 = value_16
        value_18 = local_t2p_l489_42336b02b8_11
        value_19 = local_t2p_l490_58e23165ad_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l491_126243e8fb_20 = value_20
        value_22 = local_t2p_l491_126243e8fb_20
        value_23 = local_t2p_l489_42336b02b8_11
        value_24 = local_t2p_l490_58e23165ad_16
        value_25 = local_t2p_l487_b0a398fc1c_5
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l492_e3178678e3_27 = _Cell(value_27)
        value_29 = local_t2p_l492_e3178678e3_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_30, True)
        value_32 = value_31
        value_33 = local_t2p_l488_78b76163f2_7
        value_34 = local_t2p_l483_22f2ebc3d5_1
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "buffer", True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "length", True)
        value_38 = local_t2p_l483_22f2ebc3d5_1
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "bufferSize", True)
        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_37, value_40, True)
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_41, True)
        value_43 = local_t2p_l488_78b76163f2_7
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
        value_45 = 1.0
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_44, value_46, True)
        value_48 = value_47
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
        if value_50:
            value_51 = local_t2p_l483_22f2ebc3d5_1
            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "buffer", True)
            local_t2p_l493_fa8f39ed4f_53 = value_53
            value_55 = local_t2p_l493_fa8f39ed4f_53
            value_56 = "shift"
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
            value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
            local_t2p_l494_ab787e6efb_58 = value_58
            value_60 = local_t2p_l493_fa8f39ed4f_53
            value_61 = local_t2p_l494_ab787e6efb_58
            value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
            local_t2p_l495_67f356c5ec_62 = value_62
            value_64 = local_t2p_l495_67f356c5ec_62
            value_65 = local_t2p_l493_fa8f39ed4f_53
            value_66 = local_t2p_l494_ab787e6efb_58
            value_67 = _Vector([], 0)
            local_t2p_l496_5b2a6fdfe1_67 = _Cell(value_67)
            value_69 = local_t2p_l496_5b2a6fdfe1_67
            value_70 = value_69
            value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_70, True)
            value_72 = value_71
        else:
            value_73 = local_t2p_l488_78b76163f2_7
            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
            value_75 = 1.0
            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
            value_77 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_74, value_76, "Gt", True)
            value_78 = value_77
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
            value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
            if value_80:
                value_81 = local_t2p_l483_22f2ebc3d5_1
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
                value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "buffer", True)
                local_t2p_l497_ae6655a79d_83 = value_83
                value_85 = local_t2p_l497_ae6655a79d_83
                value_86 = "splice"
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_85, value_87, True)
                local_t2p_l498_469f77a78e_88 = value_88
                value_90 = local_t2p_l497_ae6655a79d_83
                value_91 = local_t2p_l498_469f77a78e_88
                value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_90, value_91, True)
                local_t2p_l499_e1383f4d52_92 = value_92
                value_94 = local_t2p_l499_e1383f4d52_92
                value_95 = local_t2p_l497_ae6655a79d_83
                value_96 = local_t2p_l498_469f77a78e_88
                value_97 = 0.0
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_97,))
                value_99 = _Cell(value_98)
                value_100 = local_t2p_l488_78b76163f2_7
                value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
                value_102 = _Cell(value_101)
                value_103 = _Vector([value_99, value_102], 2)
                local_t2p_l500_93817ce5d7_103 = _Cell(value_103)
                value_105 = local_t2p_l500_93817ce5d7_103
                value_106 = value_105
                value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_94, value_95, value_96, value_106, True)
                value_108 = value_107
            else:
                pass
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_109
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_7812a936c1 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_r_7812a936c1(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_r_7812a936c1"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_7812a936c1, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_7812a936c1:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_7812a936c1 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
