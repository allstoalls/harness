# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_292140dcde = False
def fn____npm_cache_packages_e149b34141797f1bdf_292140dcde(state, local_t2p_l360_0fb3d2e78f_0, local_t2p_l361_5f6d7b4964_1, local_t2p_l362_879b73cb89_2, local_t2p_l363_609a962c3d_3, local_t2p_l364_986e6144f4_4, local_t2p_l365_dc11485d25_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_292140dcde"
    if not _by_value:
        local_t2p_l363_609a962c3d_3 = local_t2p_l363_609a962c3d_3._value if not local_t2p_l363_609a962c3d_3._state else local_t2p_l363_609a962c3d_3.get()
        local_t2p_l364_986e6144f4_4 = local_t2p_l364_986e6144f4_4._value if not local_t2p_l364_986e6144f4_4._state else local_t2p_l364_986e6144f4_4.get()
        local_t2p_l365_dc11485d25_5 = local_t2p_l365_dc11485d25_5._value if not local_t2p_l365_dc11485d25_5._state else local_t2p_l365_dc11485d25_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_292140dcde, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_292140dcde:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_292140dcde = True
    try:
        value_7 = local_t2p_l363_609a962c3d_3
        value_8 = local_t2p_l364_986e6144f4_4
        value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_7, value_8, True)
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l366_a68c10f84e_13 = value_13
        value_15 = local_t2p_l366_a68c10f84e_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l366_a68c10f84e_13
            value_17 = value_18
        else:
            value_19 = local_t2p_l365_dc11485d25_5
            value_20 = local_t2p_l363_609a962c3d_3
            value_21 = local_t2p_l364_986e6144f4_4
            value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_21, True)
            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_19, value_22, "Gt", True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_17 = value_25
        value_26 = value_17
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = local_t2p_l363_609a962c3d_3
            local_t2p_l367_14d9630820_28 = value_28
            value_30 = local_t2p_l364_986e6144f4_4
            local_t2p_l368_362cc58a57_30 = value_30
            value_32 = local_t2p_l365_dc11485d25_5
            local_t2p_l369_94f30f14f9_32 = value_32
            value_34 = local_t2p_l367_14d9630820_28
            value_35 = local_t2p_l368_362cc58a57_30
            value_36 = local_t2p_l369_94f30f14f9_32
            value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_34, value_35, value_36, True, True)
            value_38 = local_t2p_l369_94f30f14f9_32
            value_39 = value_38
            value_40 = value_39
        else:
            pass
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f11b1fd2a = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f11b1fd2a(state, local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f11b1fd2a"
    if not _by_value:
        local_t2p_l384_0b8bfe78f7_0 = local_t2p_l384_0b8bfe78f7_0._value if not local_t2p_l384_0b8bfe78f7_0._state else local_t2p_l384_0b8bfe78f7_0.get()
        local_t2p_l385_56d5c46ce1_1 = local_t2p_l385_56d5c46ce1_1._value if not local_t2p_l385_56d5c46ce1_1._state else local_t2p_l385_56d5c46ce1_1.get()
        local_t2p_l387_4172b1a838_3 = local_t2p_l387_4172b1a838_3._value if not local_t2p_l387_4172b1a838_3._state else local_t2p_l387_4172b1a838_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f11b1fd2a, unit_51fda80c043a, unit_78b5434cbb1f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f11b1fd2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f11b1fd2a = True
    try:
        value_5 = local_t2p_l387_4172b1a838_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l384_0b8bfe78f7_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l385_56d5c46ce1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l387_4172b1a838_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l387_4172b1a838_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l387_4172b1a838_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_13d3847d72(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7be5f442c = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7be5f442c(state, local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3, local_t2p_l425_ecf64a3b95_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7be5f442c"
    if not _by_value:
        local_t2p_l424_7b20a309d4_3 = local_t2p_l424_7b20a309d4_3._value if not local_t2p_l424_7b20a309d4_3._state else local_t2p_l424_7b20a309d4_3.get()
        local_t2p_l425_ecf64a3b95_4 = local_t2p_l425_ecf64a3b95_4._value if not local_t2p_l425_ecf64a3b95_4._state else local_t2p_l425_ecf64a3b95_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7be5f442c, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7be5f442c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7be5f442c = True
    try:
        value_6 = local_t2p_l424_7b20a309d4_3
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "patterns", True)
        local_t2p_l426_7af04a8f4d_7 = value_7
        value_9 = local_t2p_l426_7af04a8f4d_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l426_7af04a8f4d_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = local_t2p_l424_7b20a309d4_3
            local_t2p_l427_7597dba74e_17 = value_17
            value_19 = "patterns"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            local_t2p_l428_bb839307d8_20 = value_20
            value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_23 = _Vector([], 0)
            local_t2p_l429_566fb868c4_23 = _Cell(value_23)
            value_25 = local_t2p_l429_566fb868c4_23
            value_26 = value_25
            value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_22, value_26, True)
            local_t2p_l430_688a88d892_27 = value_27
            value_29 = local_t2p_l427_7597dba74e_17
            value_30 = local_t2p_l428_bb839307d8_20
            value_31 = local_t2p_l430_688a88d892_27
            value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_29, value_30, value_31, True, True)
            value_33 = local_t2p_l430_688a88d892_27
            value_34 = value_33
            value_35 = value_34
            value_16 = value_35
        else:
            value_36 = local_t2p_l426_7af04a8f4d_7
            value_16 = value_36
        value_37 = value_16
        value_38 = local_t2p_l424_7b20a309d4_3
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "patterns", True)
        local_t2p_l431_a3c7a6ae7b_39 = value_39
        value_41 = local_t2p_l431_a3c7a6ae7b_39
        value_42 = "add"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
        local_t2p_l432_a407c87dff_44 = value_44
        value_46 = local_t2p_l431_a3c7a6ae7b_39
        value_47 = local_t2p_l432_a407c87dff_44
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
        local_t2p_l433_9754cc4ce1_48 = value_48
        value_50 = local_t2p_l433_9754cc4ce1_48
        value_51 = local_t2p_l431_a3c7a6ae7b_39
        value_52 = local_t2p_l432_a407c87dff_44
        value_53 = local_t2p_l425_ecf64a3b95_4
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l434_82ee72bd7a_55 = _Cell(value_55)
        value_57 = local_t2p_l434_82ee72bd7a_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_58, True)
        value_60 = value_59
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80ab921d1e = False
def fn____npm_cache_packages_e149b34141797f1bdf_80ab921d1e(state, local_t2p_l489_42336b02b8_0, local_t2p_l490_58e23165ad_1, local_t2p_l491_126243e8fb_2, local_t2p_l492_e3178678e3_3, local_t2p_l493_fa8f39ed4f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80ab921d1e"
    if not _by_value:
        local_t2p_l492_e3178678e3_3 = local_t2p_l492_e3178678e3_3._value if not local_t2p_l492_e3178678e3_3._state else local_t2p_l492_e3178678e3_3.get()
        local_t2p_l493_fa8f39ed4f_4 = local_t2p_l493_fa8f39ed4f_4._value if not local_t2p_l493_fa8f39ed4f_4._state else local_t2p_l493_fa8f39ed4f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80ab921d1e, unit_0ff292b212bb, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80ab921d1e:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80ab921d1e = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_38e5255b4d
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "narrowMin", True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l492_e3178678e3_3
        value_10 = _Cell(value_9)
        value_11 = "minimum"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l493_fa8f39ed4f_4
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "minimum", True)
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_10, value_13, value_16], 3)
        local_t2p_l494_ab787e6efb_17 = _Cell(value_17)
        value_19 = local_t2p_l494_ab787e6efb_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_20, "narrowMin", True, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6b76c9e1c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6b76c9e1c3(state, local_t2p_l935_a115a2bb49_0, local_t2p_l936_06c9f58fca_1, local_t2p_l937_05a72c8605_2, local_t2p_l938_4acf75f896_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6b76c9e1c3"
    if not _by_value:
        local_t2p_l935_a115a2bb49_0 = local_t2p_l935_a115a2bb49_0._value if not local_t2p_l935_a115a2bb49_0._state else local_t2p_l935_a115a2bb49_0.get()
        local_t2p_l936_06c9f58fca_1 = local_t2p_l936_06c9f58fca_1._value if not local_t2p_l936_06c9f58fca_1._state else local_t2p_l936_06c9f58fca_1.get()
        local_t2p_l938_4acf75f896_3 = local_t2p_l938_4acf75f896_3._value if not local_t2p_l938_4acf75f896_3._state else local_t2p_l938_4acf75f896_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b76c9e1c3, unit_51fda80c043a, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b76c9e1c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b76c9e1c3 = True
    try:
        value_5 = local_t2p_l938_4acf75f896_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l935_a115a2bb49_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l936_06c9f58fca_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l938_4acf75f896_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l938_4acf75f896_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l938_4acf75f896_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l938_4acf75f896_3
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 3.0, True)
        value_22 = _Cell(value_21)
        value_23 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75(state, value_6, value_8, value_10, value_13, value_16, value_19, value_22)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2531e6a5de = False
def fn____npm_cache_packages_e149b34141797f1bdf_2531e6a5de(state, local_t2p_l959_2bb5b029e5_0, local_t2p_l960_822107ecc4_1, local_t2p_l961_2d46d8b4ae_2, local_t2p_l962_0bd80b9ec5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2531e6a5de"
    if not _by_value:
        local_t2p_l962_0bd80b9ec5_3 = local_t2p_l962_0bd80b9ec5_3._value if not local_t2p_l962_0bd80b9ec5_3._state else local_t2p_l962_0bd80b9ec5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2531e6a5de, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2531e6a5de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2531e6a5de = True
    try:
        value_5 = local_t2p_l962_0bd80b9ec5_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "string"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2f9263c969 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2f9263c969(state, local_t2p_l1139_adc0719576_0, local_t2p_l1140_d1dba124eb_1, local_t2p_l1141_7fa8b14fcb_2, local_t2p_l1142_1894439895_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2f9263c969"
    if not _by_value:
        local_t2p_l1139_adc0719576_0 = local_t2p_l1139_adc0719576_0._value if not local_t2p_l1139_adc0719576_0._state else local_t2p_l1139_adc0719576_0.get()
        local_t2p_l1140_d1dba124eb_1 = local_t2p_l1140_d1dba124eb_1._value if not local_t2p_l1140_d1dba124eb_1._state else local_t2p_l1140_d1dba124eb_1.get()
        local_t2p_l1142_1894439895_3 = local_t2p_l1142_1894439895_3._value if not local_t2p_l1142_1894439895_3._state else local_t2p_l1142_1894439895_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f9263c969, unit_51fda80c043a, unit_d20b8c3527a4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f9263c969:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f9263c969 = True
    try:
        value_5 = local_t2p_l1142_1894439895_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1139_adc0719576_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1140_d1dba124eb_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1142_1894439895_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1142_1894439895_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1142_1894439895_3
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 2.0, True)
        value_18 = local_t2p_l1142_1894439895_3
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 3.0, True)
        value_20 = _Cell(value_19)
        value_21 = unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_44e39b24fe(state, value_6, value_8, value_10, value_12, value_15, value_17, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ef186ea68 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ef186ea68(state, local_t2p_l1248_b638bb0326_0, local_t2p_l1249_20ebb28f4c_1, local_t2p_l1250_b33f2a40c3_2, local_t2p_l1251_5e5d7c8318_3, local_t2p_l1252_ccf57baf2e_4, local_t2p_l1253_e44fae6421_5, local_t2p_l1254_322aa9bc6c_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ef186ea68"
    if not _by_value:
        local_t2p_l1251_5e5d7c8318_3 = local_t2p_l1251_5e5d7c8318_3._value if not local_t2p_l1251_5e5d7c8318_3._state else local_t2p_l1251_5e5d7c8318_3.get()
        local_t2p_l1252_ccf57baf2e_4 = local_t2p_l1252_ccf57baf2e_4._value if not local_t2p_l1252_ccf57baf2e_4._state else local_t2p_l1252_ccf57baf2e_4.get()
        local_t2p_l1253_e44fae6421_5 = local_t2p_l1253_e44fae6421_5._value if not local_t2p_l1253_e44fae6421_5._state else local_t2p_l1253_e44fae6421_5.get()
        local_t2p_l1254_322aa9bc6c_6 = local_t2p_l1254_322aa9bc6c_6._value if not local_t2p_l1254_322aa9bc6c_6._state else local_t2p_l1254_322aa9bc6c_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ef186ea68, unit_1cd8e40752bf, unit_5f1acd6a945c, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ef186ea68:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ef186ea68 = True
    try:
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "handleUnrepresentable", "handleUnrepresentable", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1251_5e5d7c8318_3
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1252_ccf57baf2e_4
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1253_e44fae6421_5
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1254_322aa9bc6c_6
        value_18 = _Cell(value_17)
        value_19 = "Map cannot be represented in JSON Schema"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_12, value_14, value_16, value_18, value_21], 5)
        local_t2p_l1255_7c2e749da2_22 = _Cell(value_22)
        value_24 = local_t2p_l1255_7c2e749da2_22
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_25, "handleUnrepresentable", True, True)
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d = False
def fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d(state, local_t2p_l1304_72c49bd72d_0, local_t2p_l1305_e2e8581b30_1, local_t2p_l1306_3a991e7162_2, local_t2p_l1307_19d812566a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d"
    if not _by_value:
        local_t2p_l1304_72c49bd72d_0 = local_t2p_l1304_72c49bd72d_0._value if not local_t2p_l1304_72c49bd72d_0._state else local_t2p_l1304_72c49bd72d_0.get()
        local_t2p_l1305_e2e8581b30_1 = local_t2p_l1305_e2e8581b30_1._value if not local_t2p_l1305_e2e8581b30_1._state else local_t2p_l1305_e2e8581b30_1.get()
        local_t2p_l1307_19d812566a_3 = local_t2p_l1307_19d812566a_3._value if not local_t2p_l1307_19d812566a_3._state else local_t2p_l1307_19d812566a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d, unit_51fda80c043a, unit_d20b8c3527a4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d = True
    try:
        value_5 = local_t2p_l1305_e2e8581b30_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1307_19d812566a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1304_72c49bd72d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1307_19d812566a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_7a7feb24b1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_036b3bbc21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_036b3bbc21(state, local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, local_t2p_l1430_1111e09a5c_2, local_t2p_l1431_9c67c33386_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_036b3bbc21"
    if not _by_value:
        local_t2p_l1428_22cf8ad1d7_0 = local_t2p_l1428_22cf8ad1d7_0._value if not local_t2p_l1428_22cf8ad1d7_0._state else local_t2p_l1428_22cf8ad1d7_0.get()
        local_t2p_l1429_2adeb15a29_1 = local_t2p_l1429_2adeb15a29_1._value if not local_t2p_l1429_2adeb15a29_1._state else local_t2p_l1429_2adeb15a29_1.get()
        local_t2p_l1431_9c67c33386_3 = local_t2p_l1431_9c67c33386_3._value if not local_t2p_l1431_9c67c33386_3._state else local_t2p_l1431_9c67c33386_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_036b3bbc21, unit_51fda80c043a, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_036b3bbc21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_036b3bbc21 = True
    try:
        value_5 = local_t2p_l1431_9c67c33386_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1428_22cf8ad1d7_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1429_2adeb15a29_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1431_9c67c33386_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_779b5607b0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_779b5607b0(state, local_t2p_l1888_4a70e2bfc5_0, local_t2p_l1889_15e4a43fb1_1, local_t2p_l1890_ed09ee3299_2, local_t2p_l1891_a5f4bf42ff_3, local_t2p_l1892_7e834fefd5_4, local_t2p_l1893_8b144a1ce0_5, local_t2p_l1894_2c10ac8920_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_779b5607b0"
    if not _by_value:
        local_t2p_l1891_a5f4bf42ff_3 = local_t2p_l1891_a5f4bf42ff_3._value if not local_t2p_l1891_a5f4bf42ff_3._state else local_t2p_l1891_a5f4bf42ff_3.get()
        local_t2p_l1892_7e834fefd5_4 = local_t2p_l1892_7e834fefd5_4._value if not local_t2p_l1892_7e834fefd5_4._state else local_t2p_l1892_7e834fefd5_4.get()
        local_t2p_l1894_2c10ac8920_6 = local_t2p_l1894_2c10ac8920_6._value if not local_t2p_l1894_2c10ac8920_6._state else local_t2p_l1894_2c10ac8920_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_779b5607b0, unit_1cd8e40752bf, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_779b5607b0:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_779b5607b0 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1895_7046e2934f_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inIsTransform", False, True)
        local_t2p_l1896_d8e19aa529_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerType", False, True)
        local_t2p_l1897_b3d2fb176d_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
        local_t2p_l1898_567562dcd4_14 = value_14
        value_16 = local_t2p_l1895_7046e2934f_8
        value_17 = local_t2p_l1891_a5f4bf42ff_3
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "_zod", True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "def", True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_19, True)
        value_21 = local_t2p_l1896_d8e19aa529_10
        value_22 = local_t2p_l1895_7046e2934f_8
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "in", True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "_zod", True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "traits", True)
        local_t2p_l1899_e0223ac5aa_26 = value_26
        value_28 = local_t2p_l1899_e0223ac5aa_26
        value_29 = "has"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l1900_6b9eb2f883_31 = value_31
        value_33 = local_t2p_l1899_e0223ac5aa_26
        value_34 = local_t2p_l1900_6b9eb2f883_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l1901_1e9e4abafe_35 = value_35
        value_37 = local_t2p_l1901_1e9e4abafe_35
        value_38 = local_t2p_l1899_e0223ac5aa_26
        value_39 = local_t2p_l1900_6b9eb2f883_31
        value_40 = "$ZodTransform"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l1902_d8903ce474_43 = _Cell(value_43)
        value_45 = local_t2p_l1902_d8903ce474_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_46, True)
        value_48 = value_47
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_48, True)
        value_50 = local_t2p_l1897_b3d2fb176d_12
        value_51 = local_t2p_l1892_7e834fefd5_4
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "io", True)
        value_53 = "input"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_52, value_54, True)
        value_56 = value_55
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
        if value_58:
            value_60 = local_t2p_l1896_d8e19aa529_10
            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
            if value_62:
                value_64 = local_t2p_l1895_7046e2934f_8
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "out", True)
                value_63 = value_66
            else:
                value_67 = local_t2p_l1895_7046e2934f_8
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "in", True)
                value_63 = value_69
            value_59 = value_63
        else:
            value_70 = local_t2p_l1895_7046e2934f_8
            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "out", True)
            value_59 = value_72
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_59, True)
        value_74 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_74 = value_74._value if not value_74._state else value_74.get()
        value_75 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_74, "processSchema", "processSchema", True)
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_77 = local_t2p_l1897_b3d2fb176d_12
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        value_79 = _Cell(value_78)
        value_80 = local_t2p_l1892_7e834fefd5_4
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l1894_2c10ac8920_6
        value_83 = _Cell(value_82)
        value_84 = _Vector([value_79, value_81, value_83], 3)
        local_t2p_l1903_468bfb5cb5_84 = _Cell(value_84)
        value_86 = local_t2p_l1903_468bfb5cb5_84
        value_87 = value_86
        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_75, value_76, value_87, "processSchema", True, True)
        value_89 = local_t2p_l1898_567562dcd4_14
        value_90 = local_t2p_l1892_7e834fefd5_4
        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "seen", True)
        local_t2p_l1904_b6d0284e8d_91 = value_91
        value_93 = local_t2p_l1904_b6d0284e8d_91
        value_94 = "get"
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_93, value_95, True)
        local_t2p_l1905_5545156cf8_96 = value_96
        value_98 = local_t2p_l1904_b6d0284e8d_91
        value_99 = local_t2p_l1905_5545156cf8_96
        value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_98, value_99, True)
        local_t2p_l1906_a90da381cf_100 = value_100
        value_102 = local_t2p_l1906_a90da381cf_100
        value_103 = local_t2p_l1904_b6d0284e8d_91
        value_104 = local_t2p_l1905_5545156cf8_96
        value_105 = local_t2p_l1891_a5f4bf42ff_3
        value_106 = _Cell(value_105)
        value_107 = _Vector([value_106], 1)
        local_t2p_l1907_0528553063_107 = _Cell(value_107)
        value_109 = local_t2p_l1907_0528553063_107
        value_110 = value_109
        value_111 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_102, value_103, value_104, value_110, True)
        value_112 = value_111
        value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_112, True)
        value_114 = local_t2p_l1898_567562dcd4_14
        value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
        local_t2p_l1908_5cafaa0419_115 = value_115
        value_117 = "ref"
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
        local_t2p_l1909_ee6cc7fb0c_118 = value_118
        value_120 = local_t2p_l1897_b3d2fb176d_12
        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
        local_t2p_l1910_b534dde5ce_121 = value_121
        value_123 = local_t2p_l1908_5cafaa0419_115
        value_124 = local_t2p_l1909_ee6cc7fb0c_118
        value_125 = local_t2p_l1910_b534dde5ce_121
        value_126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_123, value_124, value_125, True, True)
        value_127 = local_t2p_l1910_b534dde5ce_121
        value_128 = value_127
        value_129 = value_128
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_130
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4514d7d363 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4514d7d363(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4514d7d363"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4514d7d363, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4514d7d363:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4514d7d363 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1ae7c2d0c3
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7691749e = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d7691749e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d7691749e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7691749e, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7691749e:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7691749e = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_470c4efe85
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_20c8a2575d = False
def fn____npm_cache_packages_e149b34141797f1bdf_20c8a2575d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_20c8a2575d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_20c8a2575d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_20c8a2575d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_20c8a2575d = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "narrowMin", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4cfd27646 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4cfd27646(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4cfd27646"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4cfd27646, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4cfd27646:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4cfd27646 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "formatMap", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d2e7b1687 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d2e7b1687(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d2e7b1687"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d2e7b1687, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d2e7b1687:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d2e7b1687 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "undefinedProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f20e2a38ea = False
def fn____npm_cache_packages_e149b34141797f1bdf_f20e2a38ea(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f20e2a38ea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f20e2a38ea, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f20e2a38ea:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f20e2a38ea = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lazyProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
