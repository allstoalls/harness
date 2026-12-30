# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a07b70663 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a07b70663(state, local_t2p_l538_5b7157ca52_0, local_t2p_l539_8d81df9e6d_1, local_t2p_l540_bee0969299_2, local_t2p_l541_21c83f85b0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a07b70663"
    if not _by_value:
        local_t2p_l538_5b7157ca52_0 = local_t2p_l538_5b7157ca52_0._value if not local_t2p_l538_5b7157ca52_0._state else local_t2p_l538_5b7157ca52_0.get()
        local_t2p_l539_8d81df9e6d_1 = local_t2p_l539_8d81df9e6d_1._value if not local_t2p_l539_8d81df9e6d_1._state else local_t2p_l539_8d81df9e6d_1.get()
        local_t2p_l541_21c83f85b0_3 = local_t2p_l541_21c83f85b0_3._value if not local_t2p_l541_21c83f85b0_3._state else local_t2p_l541_21c83f85b0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a07b70663, unit_3608efc98909, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a07b70663:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_e as unit_3608efc98909
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a07b70663 = True
    try:
        value_5 = local_t2p_l541_21c83f85b0_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l538_5b7157ca52_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l539_8d81df9e6d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l541_21c83f85b0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_159f47342a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2b4eb4bb48 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2b4eb4bb48(state, local_t2p_l647_f7fab69391_0, local_t2p_l648_ad779565a6_1, local_t2p_l649_05842a0753_2, local_t2p_l650_18d74559bc_3, local_t2p_l651_34cfb1359f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b4eb4bb48"
    if not _by_value:
        local_t2p_l647_f7fab69391_0 = local_t2p_l647_f7fab69391_0._value if not local_t2p_l647_f7fab69391_0._state else local_t2p_l647_f7fab69391_0.get()
        local_t2p_l648_ad779565a6_1 = local_t2p_l648_ad779565a6_1._value if not local_t2p_l648_ad779565a6_1._state else local_t2p_l648_ad779565a6_1.get()
        local_t2p_l649_05842a0753_2 = local_t2p_l649_05842a0753_2._value if not local_t2p_l649_05842a0753_2._state else local_t2p_l649_05842a0753_2.get()
        local_t2p_l651_34cfb1359f_4 = local_t2p_l651_34cfb1359f_4._value if not local_t2p_l651_34cfb1359f_4._state else local_t2p_l651_34cfb1359f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b4eb4bb48, unit_2e1e15b8e991, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b4eb4bb48:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b4eb4bb48 = True
    try:
        value_6 = local_t2p_l647_f7fab69391_0
        value_7 = local_t2p_l651_34cfb1359f_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l648_ad779565a6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l649_05842a0753_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l651_34cfb1359f_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_c4819114d9(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_108a9c5cda = False
def fn____npm_cache_packages_e149b34141797f1bdf_108a9c5cda(state, local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2, local_t2p_l706_09657225a7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_108a9c5cda"
    if not _by_value:
        local_t2p_l703_80f3c30de0_0 = local_t2p_l703_80f3c30de0_0._value if not local_t2p_l703_80f3c30de0_0._state else local_t2p_l703_80f3c30de0_0.get()
        local_t2p_l704_98633b8250_1 = local_t2p_l704_98633b8250_1._value if not local_t2p_l704_98633b8250_1._state else local_t2p_l704_98633b8250_1.get()
        local_t2p_l706_09657225a7_3 = local_t2p_l706_09657225a7_3._value if not local_t2p_l706_09657225a7_3._state else local_t2p_l706_09657225a7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_108a9c5cda, unit_51fda80c043a, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_108a9c5cda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_108a9c5cda = True
    try:
        value_5 = local_t2p_l706_09657225a7_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l703_80f3c30de0_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l704_98633b8250_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l706_09657225a7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l706_09657225a7_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l706_09657225a7_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l706_09657225a7_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = _Cell(value_18)
        value_20 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_3133192f1a(state, value_6, value_8, value_10, value_12, value_14, value_16, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1802b69a25 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1802b69a25(state, local_t2p_l874_6b05b47c9c_0, local_t2p_l875_a1e9e482e6_1, local_t2p_l876_47a0f54ff9_2, local_t2p_l877_419d30831f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1802b69a25"
    if not _by_value:
        local_t2p_l874_6b05b47c9c_0 = local_t2p_l874_6b05b47c9c_0._value if not local_t2p_l874_6b05b47c9c_0._state else local_t2p_l874_6b05b47c9c_0.get()
        local_t2p_l875_a1e9e482e6_1 = local_t2p_l875_a1e9e482e6_1._value if not local_t2p_l875_a1e9e482e6_1._state else local_t2p_l875_a1e9e482e6_1.get()
        local_t2p_l877_419d30831f_3 = local_t2p_l877_419d30831f_3._value if not local_t2p_l877_419d30831f_3._state else local_t2p_l877_419d30831f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1802b69a25, unit_51fda80c043a, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1802b69a25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1802b69a25 = True
    try:
        value_5 = local_t2p_l877_419d30831f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l874_6b05b47c9c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l875_a1e9e482e6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l877_419d30831f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l877_419d30831f_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = local_t2p_l877_419d30831f_3
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 2.0, True)
        value_18 = local_t2p_l877_419d30831f_3
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 3.0, True)
        value_20 = _Cell(value_19)
        value_21 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_553eccf8e4(state, value_6, value_8, value_10, value_13, value_15, value_17, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa225d96a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa225d96a6(state, local_t2p_l890_81eec5714b_0, local_t2p_l891_d1382abcb2_1, local_t2p_l892_9fa616feda_2, local_t2p_l893_e4f1de5e53_3, local_t2p_l894_2801a66eb1_4, local_t2p_l895_a5e669fba9_5, local_t2p_l896_cb333022e9_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa225d96a6"
    if not _by_value:
        local_t2p_l893_e4f1de5e53_3 = local_t2p_l893_e4f1de5e53_3._value if not local_t2p_l893_e4f1de5e53_3._state else local_t2p_l893_e4f1de5e53_3.get()
        local_t2p_l894_2801a66eb1_4 = local_t2p_l894_2801a66eb1_4._value if not local_t2p_l894_2801a66eb1_4._state else local_t2p_l894_2801a66eb1_4.get()
        local_t2p_l895_a5e669fba9_5 = local_t2p_l895_a5e669fba9_5._value if not local_t2p_l895_a5e669fba9_5._state else local_t2p_l895_a5e669fba9_5.get()
        local_t2p_l896_cb333022e9_6 = local_t2p_l896_cb333022e9_6._value if not local_t2p_l896_cb333022e9_6._state else local_t2p_l896_cb333022e9_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa225d96a6, unit_1cd8e40752bf, unit_5f1acd6a945c, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa225d96a6:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa225d96a6 = True
    try:
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "handleUnrepresentable", "handleUnrepresentable", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l893_e4f1de5e53_3
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l894_2801a66eb1_4
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l895_a5e669fba9_5
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l896_cb333022e9_6
        value_18 = _Cell(value_17)
        value_19 = "Void cannot be represented in JSON Schema"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_12, value_14, value_16, value_18, value_21], 5)
        local_t2p_l897_3dd52b6d85_22 = _Cell(value_22)
        value_24 = local_t2p_l897_3dd52b6d85_22
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_25, "handleUnrepresentable", True, True)
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc35fa7a8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fcc35fa7a8(state, local_t2p_l1220_2a7be5cfb2_0, local_t2p_l1221_e72ebc42ad_1, local_t2p_l1222_94c6521933_2, local_t2p_l1223_4ef665522d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fcc35fa7a8"
    if not _by_value:
        local_t2p_l1220_2a7be5cfb2_0 = local_t2p_l1220_2a7be5cfb2_0._value if not local_t2p_l1220_2a7be5cfb2_0._state else local_t2p_l1220_2a7be5cfb2_0.get()
        local_t2p_l1221_e72ebc42ad_1 = local_t2p_l1221_e72ebc42ad_1._value if not local_t2p_l1221_e72ebc42ad_1._state else local_t2p_l1221_e72ebc42ad_1.get()
        local_t2p_l1223_4ef665522d_3 = local_t2p_l1223_4ef665522d_3._value if not local_t2p_l1223_4ef665522d_3._state else local_t2p_l1223_4ef665522d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc35fa7a8, unit_51fda80c043a, unit_d20b8c3527a4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc35fa7a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc35fa7a8 = True
    try:
        value_5 = local_t2p_l1223_4ef665522d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1220_2a7be5cfb2_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1221_e72ebc42ad_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1223_4ef665522d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1223_4ef665522d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1223_4ef665522d_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1223_4ef665522d_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_6175bae26b(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca30e7f4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ca30e7f4c(state, local_t2p_l1272_9f2f24446b_0, local_t2p_l1273_f9a4ae6046_1, local_t2p_l1274_8901729a71_2, local_t2p_l1275_9115866005_3, local_t2p_l1276_43936b19d9_4, local_t2p_l1277_94638e1996_5, local_t2p_l1278_68996767a6_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ca30e7f4c"
    if not _by_value:
        local_t2p_l1275_9115866005_3 = local_t2p_l1275_9115866005_3._value if not local_t2p_l1275_9115866005_3._state else local_t2p_l1275_9115866005_3.get()
        local_t2p_l1276_43936b19d9_4 = local_t2p_l1276_43936b19d9_4._value if not local_t2p_l1276_43936b19d9_4._state else local_t2p_l1276_43936b19d9_4.get()
        local_t2p_l1277_94638e1996_5 = local_t2p_l1277_94638e1996_5._value if not local_t2p_l1277_94638e1996_5._state else local_t2p_l1277_94638e1996_5.get()
        local_t2p_l1278_68996767a6_6 = local_t2p_l1278_68996767a6_6._value if not local_t2p_l1278_68996767a6_6._state else local_t2p_l1278_68996767a6_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca30e7f4c, unit_1cd8e40752bf, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_78b5434cbb1f, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca30e7f4c:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca30e7f4c = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "json", False, True)
        local_t2p_l1279_3218deda96_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1280_d765974cf1_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "minimum", False, True)
        local_t2p_l1281_1d37910f04_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "maximum", False, True)
        local_t2p_l1282_a3c76ab328_14 = value_14
        value_16 = local_t2p_l1279_3218deda96_8
        value_17 = local_t2p_l1277_94638e1996_5
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_17, True)
        value_19 = local_t2p_l1280_d765974cf1_10
        value_20 = local_t2p_l1275_9115866005_3
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "_zod", True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "def", True)
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_22, True)
        def value_24():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_24()
            return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40), (state, ))
        value_25 = value_24()
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:2786", "aggregateChecks", 1.0, "function aggregateChecks(schema) {\n    const agg = {};\n    const def = schema._zod.def;\n    // a format schema is its own first check, same rule as $ZodType init\n    const list = schema._zod.traits.has(\"$ZodCheck\")\n        ? [schema, ...(def.checks ?? [])]\n        : (def.checks ?? []);\n    for (const ch of list)\n        contributors[ch._zod.def.check]?.(agg, ch._zod.def);\n    // reconcile with the bag so third-party onattach contributions still land; first-party residue is never tighter than the fold, so merging it back is idempotent for one and additive for the other\n    const bag = schema._zod.bag;\n    if (bag.minimum !== undefined)\n        narrowMin(agg, \"minimum\", bag.minimum);\n    if (bag.exclusiveMinimum !== undefined)\n        narrowMin(agg, \"exclusiveMinimum\", bag.exclusiveMinimum);\n    if (bag.maximum !== undefined)\n        narrowMax(agg, \"maximum\", bag.maximum);\n    if (bag.exclusiveMaximum !== undefined)\n        narrowMax(agg, \"exclusiveMaximum\", bag.exclusiveMaximum);\n    if (bag.multipleOf !== undefined)\n        addDivisor(agg, bag.multipleOf);\n    if (bag.format !== undefined) {\n        agg.format ?? (agg.format = bag.format);\n        if (bag.format.includes(\"int\"))\n            agg.isInt = true;\n    }\n    if (bag.mime)\n        intersectMime(agg, bag.mime);\n    for (const pattern of bag.patterns ?? [])\n        addPattern(agg, pattern);\n    return agg;\n}", True, True, value_25, True)
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = local_t2p_l1275_9115866005_3
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l1283_c52587626a_30 = _Cell(value_30)
        value_32 = local_t2p_l1283_c52587626a_30
        value_33 = value_32
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_26, value_27, value_33, "aggregateChecks", True, True)
        value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_34, True)
        local_t2p_l1284_8eb395771a_35 = value_35
        value_37 = local_t2p_l1281_1d37910f04_12
        value_38 = local_t2p_l1284_8eb395771a_35
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "minimum", True)
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_39, True)
        value_41 = local_t2p_l1282_a3c76ab328_14
        value_42 = local_t2p_l1284_8eb395771a_35
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "maximum", True)
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_43, True)
        value_45 = local_t2p_l1281_1d37910f04_12
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
        value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_46, True)
        value_48 = value_47
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = "number"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_49, value_51, True)
        value_53 = value_52
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54, True)
        if value_55:
            value_56 = local_t2p_l1279_3218deda96_8
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            local_t2p_l1285_349f76df3f_57 = value_57
            value_59 = "minItems"
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            local_t2p_l1286_6858a65314_60 = value_60
            value_62 = local_t2p_l1281_1d37910f04_12
            value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
            local_t2p_l1287_6c91ae2312_63 = value_63
            value_65 = local_t2p_l1285_349f76df3f_57
            value_66 = local_t2p_l1286_6858a65314_60
            value_67 = local_t2p_l1287_6c91ae2312_63
            value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_65, value_66, value_67, True, True)
            value_69 = local_t2p_l1287_6c91ae2312_63
            value_70 = value_69
            value_71 = value_70
        else:
            pass
        value_72 = local_t2p_l1282_a3c76ab328_14
        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
        value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_73, True)
        value_75 = value_74
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
        value_77 = "number"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_76, value_78, True)
        value_80 = value_79
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
        if value_82:
            value_83 = local_t2p_l1279_3218deda96_8
            value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
            local_t2p_l1288_bb17b16ab2_84 = value_84
            value_86 = "maxItems"
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
            local_t2p_l1289_4acf7b4858_87 = value_87
            value_89 = local_t2p_l1282_a3c76ab328_14
            value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
            local_t2p_l1290_1f4f246d68_90 = value_90
            value_92 = local_t2p_l1288_bb17b16ab2_84
            value_93 = local_t2p_l1289_4acf7b4858_87
            value_94 = local_t2p_l1290_1f4f246d68_90
            value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_92, value_93, value_94, True, True)
            value_96 = local_t2p_l1290_1f4f246d68_90
            value_97 = value_96
            value_98 = value_97
        else:
            pass
        value_99 = local_t2p_l1279_3218deda96_8
        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
        local_t2p_l1291_6c83bfb5c3_100 = value_100
        value_102 = "type"
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
        local_t2p_l1292_b7f473c893_103 = value_103
        value_105 = "array"
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
        local_t2p_l1293_d1227a5353_106 = value_106
        value_108 = local_t2p_l1291_6c83bfb5c3_100
        value_109 = local_t2p_l1292_b7f473c893_103
        value_110 = local_t2p_l1293_d1227a5353_106
        value_111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_108, value_109, value_110, True, True)
        value_112 = local_t2p_l1293_d1227a5353_106
        value_113 = value_112
        value_114 = value_113
        value_115 = local_t2p_l1279_3218deda96_8
        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
        local_t2p_l1294_54ab7f0ac5_116 = value_116
        value_118 = "items"
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
        local_t2p_l1295_bfe53dcffb_119 = value_119
        value_121 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_121 = value_121._value if not value_121._state else value_121.get()
        value_122 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_121, "processSchema", "processSchema", True)
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_124 = local_t2p_l1280_d765974cf1_10
        value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
        value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_125, "element", True)
        value_127 = _Cell(value_126)
        value_128 = local_t2p_l1276_43936b19d9_4
        value_129 = _Cell(value_128)
        value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1296_9c730cf0af_130 = value_130
        value_132 = local_t2p_l1296_9c730cf0af_130
        value_133 = local_t2p_l1278_68996767a6_6
        value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_132, value_133, True)
        value_135 = local_t2p_l1296_9c730cf0af_130
        value_136 = _Vector([], 0)
        local_t2p_l1297_92a6578337_136 = _Cell(value_136)
        value_138 = local_t2p_l1297_92a6578337_136
        value_139 = local_t2p_l1278_68996767a6_6
        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "path", True)
        value_141 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_138, value_140, True)
        value_142 = local_t2p_l1297_92a6578337_136._value if not local_t2p_l1297_92a6578337_136._state else local_t2p_l1297_92a6578337_136.get()
        value_143 = "items"
        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
        value_145 = value_142.capacity
        try:
            value_142.cells.append(_Cell(value_144))
            value_146 = len(value_142.cells)
            value_142.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
            if value_142.capacity != value_145:
                value_142.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_147 = local_t2p_l1297_92a6578337_136
        value_148 = value_147
        value_149 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_148, True)
        value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_135, "path", value_149, True)
        value_151 = local_t2p_l1296_9c730cf0af_130
        value_152 = value_151
        value_153 = _Cell(value_152)
        value_154 = _Vector([value_127, value_129, value_153], 3)
        local_t2p_l1298_908198bfe8_154 = _Cell(value_154)
        value_156 = local_t2p_l1298_908198bfe8_154
        value_157 = value_156
        value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_122, value_123, value_157, "processSchema", True, True)
        local_t2p_l1299_edf5fcfe9a_158 = value_158
        value_160 = local_t2p_l1294_54ab7f0ac5_116
        value_161 = local_t2p_l1295_bfe53dcffb_119
        value_162 = local_t2p_l1299_edf5fcfe9a_158
        value_163 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_160, value_161, value_162, True, True)
        value_164 = local_t2p_l1299_edf5fcfe9a_158
        value_165 = value_164
        value_166 = value_165
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_167
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cf9297da1f = False
def fn____npm_cache_packages_e149b34141797f1bdf_cf9297da1f(state, local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cf9297da1f"
    if not _by_value:
        local_t2p_l1415_7f79b0c548_0 = local_t2p_l1415_7f79b0c548_0._value if not local_t2p_l1415_7f79b0c548_0._state else local_t2p_l1415_7f79b0c548_0.get()
        local_t2p_l1416_b1b9360b0e_1 = local_t2p_l1416_b1b9360b0e_1._value if not local_t2p_l1416_b1b9360b0e_1._state else local_t2p_l1416_b1b9360b0e_1.get()
        local_t2p_l1418_902e7ed3e9_3 = local_t2p_l1418_902e7ed3e9_3._value if not local_t2p_l1418_902e7ed3e9_3._state else local_t2p_l1418_902e7ed3e9_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf9297da1f, unit_51fda80c043a, unit_8372636341b8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf9297da1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf9297da1f = True
    try:
        value_5 = local_t2p_l1418_902e7ed3e9_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1415_7f79b0c548_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1416_b1b9360b0e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1418_902e7ed3e9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1418_902e7ed3e9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1418_902e7ed3e9_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1418_902e7ed3e9_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_a889a35216(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_903b0a7f2d = False
def fn____npm_cache_packages_e149b34141797f1bdf_903b0a7f2d(state, local_t2p_l1977_65456ad143_0, local_t2p_l1978_833417d2ba_1, local_t2p_l1979_35e71cff7b_2, local_t2p_l1980_83959ea4b5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_903b0a7f2d"
    if not _by_value:
        local_t2p_l1977_65456ad143_0 = local_t2p_l1977_65456ad143_0._value if not local_t2p_l1977_65456ad143_0._state else local_t2p_l1977_65456ad143_0.get()
        local_t2p_l1978_833417d2ba_1 = local_t2p_l1978_833417d2ba_1._value if not local_t2p_l1978_833417d2ba_1._state else local_t2p_l1978_833417d2ba_1.get()
        local_t2p_l1980_83959ea4b5_3 = local_t2p_l1980_83959ea4b5_3._value if not local_t2p_l1980_83959ea4b5_3._state else local_t2p_l1980_83959ea4b5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_903b0a7f2d, unit_51fda80c043a, unit_c25c392dde60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_903b0a7f2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_c as unit_c25c392dde60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_903b0a7f2d = True
    try:
        value_5 = local_t2p_l1980_83959ea4b5_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1977_65456ad143_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1978_833417d2ba_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1980_83959ea4b5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1980_83959ea4b5_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1980_83959ea4b5_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1980_83959ea4b5_3
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 3.0, True)
        value_20 = unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_3050b5f21b(state, value_6, value_8, value_10, value_12, value_14, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_37b8a1a9b5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_37b8a1a9b5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_37b8a1a9b5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_37b8a1a9b5, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_37b8a1a9b5:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_37b8a1a9b5 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_72d5435ba5
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a50f695e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a50f695e0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a50f695e0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a50f695e0, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a50f695e0:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a50f695e0 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c96f42f81d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8dd7ff32 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4e8dd7ff32(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4e8dd7ff32"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8dd7ff32, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8dd7ff32:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8dd7ff32 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_84753bbccc
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e7e27bd6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e7e27bd6f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e7e27bd6f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e7e27bd6f, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e7e27bd6f:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e7e27bd6f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_da4d0bfeac
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3fff549e15 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3fff549e15(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3fff549e15"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3fff549e15, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3fff549e15:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3fff549e15 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "intersectionProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
