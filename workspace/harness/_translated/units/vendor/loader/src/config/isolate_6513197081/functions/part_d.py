# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a033fbe7d = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0a033fbe7d(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0a033fbe7d"
    if not _by_value:
        local_t2p_l155_a896252f35_1 = local_t2p_l155_a896252f35_1._value if not local_t2p_l155_a896252f35_1._state else local_t2p_l155_a896252f35_1.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a033fbe7d, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a033fbe7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a033fbe7d = True
    try:
        value_4 = "#"
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = local_t2p_l155_a896252f35_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "entry", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "options", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "id", True)
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_5, value_9, True)
        return value_10
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__f8f28303e5 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__f8f28303e5(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__f8f28303e5"
    if not _by_value:
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
        local_t2p_l181_d33c509333_2 = local_t2p_l181_d33c509333_2._value if not local_t2p_l181_d33c509333_2._state else local_t2p_l181_d33c509333_2.get()
        local_t2p_l182_cadb927072_3 = local_t2p_l182_cadb927072_3._value if not local_t2p_l182_cadb927072_3._state else local_t2p_l182_cadb927072_3.get()
        local_t2p_l183_c8ce4b4dfb_4 = local_t2p_l183_c8ce4b4dfb_4._value if not local_t2p_l183_c8ce4b4dfb_4._state else local_t2p_l183_c8ce4b4dfb_4.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f8f28303e5, unit_3d0c4d3b503e, unit_ac73ed8aef22
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f8f28303e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f8f28303e5 = True
    try:
        value_6 = local_t2p_l181_d33c509333_2
        value_7 = local_t2p_l180_1b5db7117d_1
        value_8 = _Vector([], 0)
        local_t2p_l184_b59a86a168_8 = _Cell(value_8)
        value_10 = local_t2p_l184_b59a86a168_8
        value_11 = value_10
        value_12 = local_t2p_l183_c8ce4b4dfb_4
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, value_6, value_7, value_11, value_12, True)
        value_14 = local_t2p_l180_1b5db7117d_1
        value_15 = local_t2p_l182_cadb927072_3
        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_14, "label", value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_0 = local_t2p_l190_f685e4f0ec_0._value if not local_t2p_l190_f685e4f0ec_0._state else local_t2p_l190_f685e4f0ec_0.get()
        local_t2p_l191_cb775d94fb_1 = local_t2p_l191_cb775d94fb_1._value if not local_t2p_l191_cb775d94fb_1._state else local_t2p_l191_cb775d94fb_1.get()
        local_t2p_l193_447a231ebb_3 = local_t2p_l193_447a231ebb_3._value if not local_t2p_l193_447a231ebb_3._state else local_t2p_l193_447a231ebb_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, unit_51fda80c043a, unit_acda9812ac6f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e = True
    try:
        value_5 = local_t2p_l191_cb775d94fb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l193_447a231ebb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l190_f685e4f0ec_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l193_447a231ebb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_norm_60cf86ac68(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ce1361f36b = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ce1361f36b(state, local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2, local_t2p_l234_99f8724dff_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ce1361f36b"
    if not _by_value:
        local_t2p_l234_99f8724dff_3 = local_t2p_l234_99f8724dff_3._value if not local_t2p_l234_99f8724dff_3._state else local_t2p_l234_99f8724dff_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ce1361f36b, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ce1361f36b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ce1361f36b = True
    try:
        value_5 = local_t2p_l234_99f8724dff_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "ctx", True)
        local_t2p_l235_26c22d455c_6 = value_6
        value_8 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "Context", "Context", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "intercept", True)
        local_t2p_l236_fe30b3e5b5_10 = value_10
        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l237_c486ecb3d7_12 = value_12
        value_14 = local_t2p_l237_c486ecb3d7_12
        value_15 = "create"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l238_82cc8a8f4f_17 = value_17
        value_19 = local_t2p_l237_c486ecb3d7_12
        value_20 = local_t2p_l238_82cc8a8f4f_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l239_4a1fc9c484_21 = value_21
        value_23 = local_t2p_l239_4a1fc9c484_21
        value_24 = local_t2p_l237_c486ecb3d7_12
        value_25 = local_t2p_l238_82cc8a8f4f_17
        value_26 = local_t2p_l234_99f8724dff_3
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "ctx", True)
        value_28 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_28, "Context", "Context", True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "intercept", True)
        value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_27, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l240_b2de68daa3_33 = _Cell(value_33)
        value_35 = local_t2p_l240_b2de68daa3_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_36, True)
        value_38 = value_37
        local_t2p_l241_ea025e53d8_38 = value_38
        value_40 = local_t2p_l235_26c22d455c_6
        value_41 = local_t2p_l236_fe30b3e5b5_10
        value_42 = local_t2p_l241_ea025e53d8_38
        value_43 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_40, value_41, value_42, True, True)
        value_44 = local_t2p_l241_ea025e53d8_38
        value_45 = value_44
        value_46 = value_45
        value_47 = local_t2p_l234_99f8724dff_3
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "ctx", True)
        local_t2p_l242_b6edf2537f_48 = value_48
        value_50 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_50 = value_50._value if not value_50._state else value_50.get()
        value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_50, "Context", "Context", True)
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "isolate", True)
        local_t2p_l243_ca8ea9adc4_52 = value_52
        value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l244_a1c0e986e2_54 = value_54
        value_56 = local_t2p_l244_a1c0e986e2_54
        value_57 = "create"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_58, True)
        local_t2p_l245_2dbae27358_59 = value_59
        value_61 = local_t2p_l244_a1c0e986e2_54
        value_62 = local_t2p_l245_2dbae27358_59
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_61, value_62, True)
        local_t2p_l246_0cb76d6b74_63 = value_63
        value_65 = local_t2p_l246_0cb76d6b74_63
        value_66 = local_t2p_l244_a1c0e986e2_54
        value_67 = local_t2p_l245_2dbae27358_59
        value_68 = local_t2p_l234_99f8724dff_3
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "ctx", True)
        value_70 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_70 = value_70._value if not value_70._state else value_70.get()
        value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_70, "Context", "Context", True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "isolate", True)
        value_73 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_69, value_72, True)
        value_74 = _Cell(value_73)
        value_75 = _Vector([value_74], 1)
        local_t2p_l247_8ba40fafca_75 = _Cell(value_75)
        value_77 = local_t2p_l247_8ba40fafca_75
        value_78 = value_77
        value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_65, value_66, value_67, value_78, True)
        value_80 = value_79
        local_t2p_l248_babe08786a_80 = value_80
        value_82 = local_t2p_l242_b6edf2537f_48
        value_83 = local_t2p_l243_ca8ea9adc4_52
        value_84 = local_t2p_l248_babe08786a_80
        value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_82, value_83, value_84, True, True)
        value_86 = local_t2p_l248_babe08786a_80
        value_87 = value_86
        value_88 = value_87
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_89
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__f9f019ba07 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__f9f019ba07(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__f9f019ba07"
    if not _by_value:
        local_t2p_l374_9ec5c4477e_0 = local_t2p_l374_9ec5c4477e_0._value if not local_t2p_l374_9ec5c4477e_0._state else local_t2p_l374_9ec5c4477e_0.get()
        local_t2p_l375_d66d67585e_1 = local_t2p_l375_d66d67585e_1._value if not local_t2p_l375_d66d67585e_1._state else local_t2p_l375_d66d67585e_1.get()
        local_t2p_l376_fb16f85676_2 = local_t2p_l376_fb16f85676_2._value if not local_t2p_l376_fb16f85676_2._state else local_t2p_l376_fb16f85676_2.get()
        local_t2p_l377_3c3776ac74_3 = local_t2p_l377_3c3776ac74_3._value if not local_t2p_l377_3c3776ac74_3._state else local_t2p_l377_3c3776ac74_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f9f019ba07, unit_4d89f1d7a209, unit_5e7fb6711d90, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f9f019ba07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_3 as unit_5e7fb6711d90
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f9f019ba07 = True
    try:
        value_5 = local_t2p_l377_3c3776ac74_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "entry_2917", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "ctx", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "reflect", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "store", True)
        local_t2p_l378_4cbf8bf8ea_9 = value_9
        value_11 = local_t2p_l377_3c3776ac74_3
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, "symbol2_4526", True)
        local_t2p_l379_bc5cb47596_12 = value_12
        value_14 = local_t2p_l377_3c3776ac74_3
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, "impl_4587", True)
        local_t2p_l380_2a14d53fa9_15 = value_15
        value_17 = local_t2p_l378_4cbf8bf8ea_9
        value_18 = local_t2p_l379_bc5cb47596_12
        value_19 = local_t2p_l380_2a14d53fa9_15
        value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_17, value_18, value_19, True, True)
        value_21 = local_t2p_l380_2a14d53fa9_15
        value_22 = value_21
        value_23 = value_22
        value_24 = local_t2p_l377_3c3776ac74_3
        value_25 = local_t2p_l374_9ec5c4477e_0
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l375_d66d67585e_1
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l376_fb16f85676_2
        value_30 = _Cell(value_29)
        def value_31(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                value_34 = _Cell(value_33)
                value_35 = capture1._value if not capture1._state else capture1.get()
                value_36 = _Cell(value_35)
                value_37 = capture2._value if not capture2._state else capture2.get()
                value_38 = _Cell(value_37)
                return value_31(value_34, value_36, value_38)
            return _Function(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983, invoke, clone, state._function_code(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983), (state, capture0, capture1, capture2,))
        value_39 = value_31(value_26, value_28, value_30)
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__263e9d8a8d = False
def fn_vendor_loader_src_config_isolate_ts_t2p__263e9d8a8d(state, local_t2p_l394_ee865972b1_0, local_t2p_l395_a63f6b0a08_1, local_t2p_l396_9ca710b6bd_2, local_t2p_l397_42544d1d8d_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__263e9d8a8d"
    if not _by_value:
        local_t2p_l394_ee865972b1_0 = local_t2p_l394_ee865972b1_0._value if not local_t2p_l394_ee865972b1_0._state else local_t2p_l394_ee865972b1_0.get()
        local_t2p_l395_a63f6b0a08_1 = local_t2p_l395_a63f6b0a08_1._value if not local_t2p_l395_a63f6b0a08_1._state else local_t2p_l395_a63f6b0a08_1.get()
        local_t2p_l396_9ca710b6bd_2 = local_t2p_l396_9ca710b6bd_2._value if not local_t2p_l396_9ca710b6bd_2._state else local_t2p_l396_9ca710b6bd_2.get()
        local_t2p_l397_42544d1d8d_3 = local_t2p_l397_42544d1d8d_3._value if not local_t2p_l397_42544d1d8d_3._state else local_t2p_l397_42544d1d8d_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__263e9d8a8d, unit_a28d0c353178, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__263e9d8a8d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__263e9d8a8d = True
    try:
        value_5 = local_t2p_l397_42544d1d8d_3
        value_6 = local_t2p_l397_42544d1d8d_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "impl_4587", value_7, True)
        value_9 = local_t2p_l397_42544d1d8d_3
        value_10 = local_t2p_l394_ee865972b1_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l395_a63f6b0a08_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l396_9ca710b6bd_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__0dfdefb27f(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__0dfdefb27f, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__0dfdefb27f), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0cb542a538 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0cb542a538(state, local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1, local_t2p_l404_5f22ac6c13_2, local_t2p_l405_1e5446f27f_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0cb542a538"
    if not _by_value:
        local_t2p_l402_f15f260e94_0 = local_t2p_l402_f15f260e94_0._value if not local_t2p_l402_f15f260e94_0._state else local_t2p_l402_f15f260e94_0.get()
        local_t2p_l403_6b35d8057f_1 = local_t2p_l403_6b35d8057f_1._value if not local_t2p_l403_6b35d8057f_1._state else local_t2p_l403_6b35d8057f_1.get()
        local_t2p_l404_5f22ac6c13_2 = local_t2p_l404_5f22ac6c13_2._value if not local_t2p_l404_5f22ac6c13_2._state else local_t2p_l404_5f22ac6c13_2.get()
        local_t2p_l405_1e5446f27f_3 = local_t2p_l405_1e5446f27f_3._value if not local_t2p_l405_1e5446f27f_3._state else local_t2p_l405_1e5446f27f_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0cb542a538, unit_0855831083a6, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0cb542a538:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0cb542a538 = True
    try:
        value_5 = local_t2p_l405_1e5446f27f_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "impl_4587", "impl", False, True)
        value_7 = local_t2p_l405_1e5446f27f_3
        value_8 = local_t2p_l402_f15f260e94_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l403_6b35d8057f_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l404_5f22ac6c13_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__4123736a0f(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__4123736a0f, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__4123736a0f), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__4af0ee90d8 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__4af0ee90d8(state, local_t2p_l478_ae37251f97_0, local_t2p_l479_05409d6a8c_1, local_t2p_l480_3616a0eccc_2, local_t2p_l481_b96326ab50_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__4af0ee90d8"
    if not _by_value:
        local_t2p_l478_ae37251f97_0 = local_t2p_l478_ae37251f97_0._value if not local_t2p_l478_ae37251f97_0._state else local_t2p_l478_ae37251f97_0.get()
        local_t2p_l479_05409d6a8c_1 = local_t2p_l479_05409d6a8c_1._value if not local_t2p_l479_05409d6a8c_1._state else local_t2p_l479_05409d6a8c_1.get()
        local_t2p_l480_3616a0eccc_2 = local_t2p_l480_3616a0eccc_2._value if not local_t2p_l480_3616a0eccc_2._state else local_t2p_l480_3616a0eccc_2.get()
        local_t2p_l481_b96326ab50_3 = local_t2p_l481_b96326ab50_3._value if not local_t2p_l481_b96326ab50_3._state else local_t2p_l481_b96326ab50_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4af0ee90d8, unit_1ff4e8910549, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4af0ee90d8:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4af0ee90d8 = True
    try:
        value_5 = local_t2p_l481_b96326ab50_3
        value_6 = local_t2p_l481_b96326ab50_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "next_2924", True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _Vector([], 0)
        local_t2p_l482_951451dd01_9 = _Cell(value_9)
        value_11 = local_t2p_l482_951451dd01_9
        value_12 = value_11
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_12, "next", True, True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_13, True)
        value_15 = local_t2p_l481_b96326ab50_3
        value_16 = local_t2p_l478_ae37251f97_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l479_05409d6a8c_1
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l480_3616a0eccc_2
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__ef6b2728a8(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                return value_22(value_25, value_27, value_29)
            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__ef6b2728a8, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__ef6b2728a8), (state, capture0, capture1, capture2,))
        value_30 = value_22(value_17, value_19, value_21)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee = False
def fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee(state, local_t2p_l506_edb8dfdf9f_0, local_t2p_l507_974132fc1e_1, local_t2p_l508_c00033ee7a_2, local_t2p_l509_30ff9f5cf5_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee"
    if not _by_value:
        local_t2p_l506_edb8dfdf9f_0 = local_t2p_l506_edb8dfdf9f_0._value if not local_t2p_l506_edb8dfdf9f_0._state else local_t2p_l506_edb8dfdf9f_0.get()
        local_t2p_l507_974132fc1e_1 = local_t2p_l507_974132fc1e_1._value if not local_t2p_l507_974132fc1e_1._state else local_t2p_l507_974132fc1e_1.get()
        local_t2p_l508_c00033ee7a_2 = local_t2p_l508_c00033ee7a_2._value if not local_t2p_l508_c00033ee7a_2._state else local_t2p_l508_c00033ee7a_2.get()
        local_t2p_l509_30ff9f5cf5_3 = local_t2p_l509_30ff9f5cf5_3._value if not local_t2p_l509_30ff9f5cf5_3._state else local_t2p_l509_30ff9f5cf5_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d7066306e858, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_6 as unit_d7066306e858
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l510_f728cb540b_5 = value_5
        value_7 = local_t2p_l510_f728cb540b_5
        value_8 = "setPrototypeOf"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l511_fda375da5f_10 = value_10
        value_12 = local_t2p_l510_f728cb540b_5
        value_13 = local_t2p_l511_fda375da5f_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l512_06d1e42187_14 = value_14
        value_16 = local_t2p_l512_06d1e42187_14
        value_17 = local_t2p_l510_f728cb540b_5
        value_18 = local_t2p_l511_fda375da5f_10
        value_19 = local_t2p_l509_30ff9f5cf5_3
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "entry_2917", True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "ctx", True)
        value_22 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_22, "Context", "Context", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "isolate", True)
        value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_21, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l509_30ff9f5cf5_3
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_27, "entry_2917", True)
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "parent", True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "ctx", True)
        value_31 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_31, "Context", "Context", True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "isolate", True)
        value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_30, value_33, True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_26, value_35], 2)
        local_t2p_l513_e75f8ec5d5_36 = _Cell(value_36)
        value_38 = local_t2p_l513_e75f8ec5d5_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_39, True)
        value_41 = value_40
        value_42 = local_t2p_l509_30ff9f5cf5_3
        value_43 = local_t2p_l506_edb8dfdf9f_0
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l507_974132fc1e_1
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l508_c00033ee7a_2
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                value_52 = _Cell(value_51)
                value_53 = capture1._value if not capture1._state else capture1.get()
                value_54 = _Cell(value_53)
                value_55 = capture2._value if not capture2._state else capture2.get()
                value_56 = _Cell(value_55)
                return value_49(value_52, value_54, value_56)
            return _Function(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88, invoke, clone, state._function_code(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88), (state, capture0, capture1, capture2,))
        value_57 = value_49(value_44, value_46, value_48)
        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_57, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984(state, local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l561_b018810c9d_2, local_t2p_l562_5ff29ab6b7_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984"
    if not _by_value:
        local_t2p_l559_2c535902bc_0 = local_t2p_l559_2c535902bc_0._value if not local_t2p_l559_2c535902bc_0._state else local_t2p_l559_2c535902bc_0.get()
        local_t2p_l560_5d6fc149fa_1 = local_t2p_l560_5d6fc149fa_1._value if not local_t2p_l560_5d6fc149fa_1._state else local_t2p_l560_5d6fc149fa_1.get()
        local_t2p_l561_b018810c9d_2 = local_t2p_l561_b018810c9d_2._value if not local_t2p_l561_b018810c9d_2._state else local_t2p_l561_b018810c9d_2.get()
        local_t2p_l562_5ff29ab6b7_3 = local_t2p_l562_5ff29ab6b7_3._value if not local_t2p_l562_5ff29ab6b7_3._state else local_t2p_l562_5ff29ab6b7_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984, unit_a28d0c353178, unit_dde71f1f5d0a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984 = True
    try:
        value_5 = local_t2p_l562_5ff29ab6b7_3
        value_6 = local_t2p_l562_5ff29ab6b7_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "fiber_3736", value_7, True)
        value_9 = local_t2p_l562_5ff29ab6b7_3
        value_10 = local_t2p_l559_2c535902bc_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l560_5d6fc149fa_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l561_b018810c9d_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__e6bf500293(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__e6bf500293, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__e6bf500293), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__af24c7fdef = False
def fn_vendor_loader_src_config_isolate_ts_t2p__af24c7fdef(state, local_t2p_l629_84820646ce_0, local_t2p_l630_3cf3c6f06c_1, local_t2p_l631_a651988f89_2, local_t2p_l632_8be0073996_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__af24c7fdef"
    if not _by_value:
        local_t2p_l629_84820646ce_0 = local_t2p_l629_84820646ce_0._value if not local_t2p_l629_84820646ce_0._state else local_t2p_l629_84820646ce_0.get()
        local_t2p_l630_3cf3c6f06c_1 = local_t2p_l630_3cf3c6f06c_1._value if not local_t2p_l630_3cf3c6f06c_1._state else local_t2p_l630_3cf3c6f06c_1.get()
        local_t2p_l631_a651988f89_2 = local_t2p_l631_a651988f89_2._value if not local_t2p_l631_a651988f89_2._state else local_t2p_l631_a651988f89_2.get()
        local_t2p_l632_8be0073996_3 = local_t2p_l632_8be0073996_3._value if not local_t2p_l632_8be0073996_3._state else local_t2p_l632_8be0073996_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__af24c7fdef, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_85a185a4b744, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__af24c7fdef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__af24c7fdef = True
    try:
        value_5 = local_t2p_l632_8be0073996_3
        value_6 = local_t2p_l630_3cf3c6f06c_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l633_e0a42c7c9f_7 = value_7
        value_9 = local_t2p_l632_8be0073996_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_9, "name_3370", True)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        local_t2p_l634_a026369f9e_11 = value_11
        value_13 = local_t2p_l633_e0a42c7c9f_7
        value_14 = local_t2p_l634_a026369f9e_11
        value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_13, value_14, True)
        local_t2p_l635_82f0ee5a18_15 = value_15
        value_17 = local_t2p_l635_82f0ee5a18_15
        value_18 = value_17.tag
        value_19 = value_18 == 0
        value_20 = value_19
        if not value_19:
            value_21 = local_t2p_l635_82f0ee5a18_15
            value_22 = value_21.tag
            value_23 = value_22 == 1
            value_20 = value_23
        if value_20:
            value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_27 = "delim:"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = local_t2p_l632_8be0073996_3
            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_29, "name_3370", True)
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_31, True)
            value_33 = ""
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_32, value_34, True)
            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_28, value_35, True)
            value_37 = _Cell(value_36)
            value_38 = _Vector([value_37], 1)
            local_t2p_l636_6650c94c34_38 = _Cell(value_38)
            value_40 = local_t2p_l636_6650c94c34_38
            value_41 = value_40
            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_25, value_26, value_41, "Symbol", True, True)
            local_t2p_l637_47b830c661_42 = value_42
            value_44 = local_t2p_l633_e0a42c7c9f_7
            value_45 = local_t2p_l634_a026369f9e_11
            value_46 = local_t2p_l637_47b830c661_42
            value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_44, value_45, value_46, True, True)
            value_48 = local_t2p_l637_47b830c661_42
            value_49 = value_48
            value_24 = value_49
        else:
            value_50 = local_t2p_l635_82f0ee5a18_15
            value_24 = value_50
        value_51 = value_24
        value_52 = value_51
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_52, True)
        value_54 = local_t2p_l632_8be0073996_3
        value_55 = local_t2p_l629_84820646ce_0
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l630_3cf3c6f06c_1
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l631_a651988f89_2
        value_60 = _Cell(value_59)
        def value_61(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__a7531be1ff(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                value_64 = _Cell(value_63)
                value_65 = capture1._value if not capture1._state else capture1.get()
                value_66 = _Cell(value_65)
                value_67 = capture2._value if not capture2._state else capture2.get()
                value_68 = _Cell(value_67)
                return value_61(value_64, value_66, value_68)
            return _Function(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__a7531be1ff, invoke, clone, state._function_code(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__a7531be1ff), (state, capture0, capture1, capture2,))
        value_69 = value_61(value_56, value_58, value_60)
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_54, value_69, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794(state, local_t2p_l687_bc56bf406b_0, local_t2p_l688_493fa9e565_1, local_t2p_l689_b1b645e8d3_2, local_t2p_l690_e5fb00f723_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794"
    if not _by_value:
        local_t2p_l687_bc56bf406b_0 = local_t2p_l687_bc56bf406b_0._value if not local_t2p_l687_bc56bf406b_0._state else local_t2p_l687_bc56bf406b_0.get()
        local_t2p_l688_493fa9e565_1 = local_t2p_l688_493fa9e565_1._value if not local_t2p_l688_493fa9e565_1._state else local_t2p_l688_493fa9e565_1.get()
        local_t2p_l689_b1b645e8d3_2 = local_t2p_l689_b1b645e8d3_2._value if not local_t2p_l689_b1b645e8d3_2._state else local_t2p_l689_b1b645e8d3_2.get()
        local_t2p_l690_e5fb00f723_3 = local_t2p_l690_e5fb00f723_3._value if not local_t2p_l690_e5fb00f723_3._state else local_t2p_l690_e5fb00f723_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_85a185a4b744, unit_8708833b1cd3, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794 = True
    try:
        value_5 = local_t2p_l690_e5fb00f723_3
        value_6 = local_t2p_l690_e5fb00f723_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "entry_2917", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, "Context", "Context", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "isolate", True)
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_11, True)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_12, True)
        value_14 = local_t2p_l690_e5fb00f723_3
        value_15 = local_t2p_l687_bc56bf406b_0
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l688_493fa9e565_1
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l689_b1b645e8d3_2
        value_20 = _Cell(value_19)
        def value_21(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__735bf50b38(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                value_25 = capture1._value if not capture1._state else capture1.get()
                value_26 = _Cell(value_25)
                value_27 = capture2._value if not capture2._state else capture2.get()
                value_28 = _Cell(value_27)
                return value_21(value_24, value_26, value_28)
            return _Function(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__735bf50b38, invoke, clone, state._function_code(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__735bf50b38), (state, capture0, capture1, capture2,))
        value_29 = value_21(value_16, value_18, value_20)
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_29, True)
        return None
    except _Return as returned:
        return returned.value
