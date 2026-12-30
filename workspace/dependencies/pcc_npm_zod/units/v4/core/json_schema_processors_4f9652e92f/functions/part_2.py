# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_14f6872b0b = False
def fn____npm_cache_packages_e149b34141797f1bdf_14f6872b0b(state, local_t2p_l388_6f31287587_0, local_t2p_l389_3da7494dc8_1, local_t2p_l390_a7b6cdc305_2, local_t2p_l391_0a6d4143c5_3, local_t2p_l392_0156687b58_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14f6872b0b"
    if not _by_value:
        local_t2p_l391_0a6d4143c5_3 = local_t2p_l391_0a6d4143c5_3._value if not local_t2p_l391_0a6d4143c5_3._state else local_t2p_l391_0a6d4143c5_3.get()
        local_t2p_l392_0156687b58_4 = local_t2p_l392_0156687b58_4._value if not local_t2p_l392_0156687b58_4._state else local_t2p_l392_0156687b58_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14f6872b0b, unit_0ff292b212bb, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14f6872b0b:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14f6872b0b = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_38e5255b4d
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "narrowMin", True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l391_0a6d4143c5_3
        value_10 = _Cell(value_9)
        value_11 = "minimum"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l392_0156687b58_4
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_10, value_13, value_15], 3)
        local_t2p_l393_684f42a4bb_16 = _Cell(value_16)
        value_18 = local_t2p_l393_684f42a4bb_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_19, "narrowMin", True, True)
        value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_853fab6c17
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_21, "narrowMax", True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = local_t2p_l391_0a6d4143c5_3
        value_25 = _Cell(value_24)
        value_26 = "maximum"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l392_0156687b58_4
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_25, value_28, value_30], 3)
        local_t2p_l394_ee865972b1_31 = _Cell(value_31)
        value_33 = local_t2p_l394_ee865972b1_31
        value_34 = value_33
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_34, "narrowMax", True, True)
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4a2b3179de = False
def fn____npm_cache_packages_e149b34141797f1bdf_4a2b3179de(state, local_t2p_l466_b2a921a891_0, local_t2p_l467_77efe3b9a4_1, local_t2p_l468_2160f67ed6_2, local_t2p_l469_aa49a37ac2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4a2b3179de"
    if not _by_value:
        local_t2p_l466_b2a921a891_0 = local_t2p_l466_b2a921a891_0._value if not local_t2p_l466_b2a921a891_0._state else local_t2p_l466_b2a921a891_0.get()
        local_t2p_l467_77efe3b9a4_1 = local_t2p_l467_77efe3b9a4_1._value if not local_t2p_l467_77efe3b9a4_1._state else local_t2p_l467_77efe3b9a4_1.get()
        local_t2p_l469_aa49a37ac2_3 = local_t2p_l469_aa49a37ac2_3._value if not local_t2p_l469_aa49a37ac2_3._state else local_t2p_l469_aa49a37ac2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a2b3179de, unit_51fda80c043a, unit_8372636341b8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a2b3179de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a2b3179de = True
    try:
        value_5 = local_t2p_l469_aa49a37ac2_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l466_b2a921a891_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l467_77efe3b9a4_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l469_aa49a37ac2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l469_aa49a37ac2_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_674d74a983(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa46fb8218 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa46fb8218(state, local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3, local_t2p_l474_1c07885d0b_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa46fb8218"
    if not _by_value:
        local_t2p_l473_c953517ffb_3 = local_t2p_l473_c953517ffb_3._value if not local_t2p_l473_c953517ffb_3._state else local_t2p_l473_c953517ffb_3.get()
        local_t2p_l474_1c07885d0b_4 = local_t2p_l474_1c07885d0b_4._value if not local_t2p_l474_1c07885d0b_4._state else local_t2p_l474_1c07885d0b_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa46fb8218, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa46fb8218:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa46fb8218 = True
    try:
        value_6 = local_t2p_l473_c953517ffb_3
        local_t2p_l475_7e914a0058_6 = value_6
        value_8 = "format"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        local_t2p_l476_ffeb3cef7b_9 = value_9
        value_11 = local_t2p_l474_1c07885d0b_4
        local_t2p_l477_c38470c0d3_11 = value_11
        value_13 = local_t2p_l475_7e914a0058_6
        value_14 = local_t2p_l476_ffeb3cef7b_9
        value_15 = local_t2p_l477_c38470c0d3_11
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_13, value_14, value_15, True, True)
        value_17 = local_t2p_l477_c38470c0d3_11
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l474_1c07885d0b_4
        local_t2p_l478_ae37251f97_20 = value_20
        value_22 = local_t2p_l478_ae37251f97_20
        value_23 = "includes"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l479_05409d6a8c_25 = value_25
        value_27 = local_t2p_l478_ae37251f97_20
        value_28 = local_t2p_l479_05409d6a8c_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l480_3616a0eccc_29 = value_29
        value_31 = local_t2p_l480_3616a0eccc_29
        value_32 = local_t2p_l478_ae37251f97_20
        value_33 = local_t2p_l479_05409d6a8c_25
        value_34 = "int"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l481_b96326ab50_37 = _Cell(value_37)
        value_39 = local_t2p_l481_b96326ab50_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_40, True)
        value_42 = value_41
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        if value_43:
            value_44 = local_t2p_l473_c953517ffb_3
            local_t2p_l482_951451dd01_44 = value_44
            value_46 = "isInt"
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
            local_t2p_l483_22f2ebc3d5_47 = value_47
            value_49 = True
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
            local_t2p_l484_6f79ce13b2_50 = value_50
            value_52 = local_t2p_l482_951451dd01_44
            value_53 = local_t2p_l483_22f2ebc3d5_47
            value_54 = local_t2p_l484_6f79ce13b2_50
            value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_52, value_53, value_54, True, True)
            value_56 = local_t2p_l484_6f79ce13b2_50
            value_57 = value_56
            value_58 = value_57
        else:
            pass
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_59
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_12d127e778 = False
def fn____npm_cache_packages_e149b34141797f1bdf_12d127e778(state, local_t2p_l630_3cf3c6f06c_0, local_t2p_l631_a651988f89_1, local_t2p_l632_8be0073996_2, local_t2p_l633_e0a42c7c9f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_12d127e778"
    if not _by_value:
        local_t2p_l630_3cf3c6f06c_0 = local_t2p_l630_3cf3c6f06c_0._value if not local_t2p_l630_3cf3c6f06c_0._state else local_t2p_l630_3cf3c6f06c_0.get()
        local_t2p_l631_a651988f89_1 = local_t2p_l631_a651988f89_1._value if not local_t2p_l631_a651988f89_1._state else local_t2p_l631_a651988f89_1.get()
        local_t2p_l633_e0a42c7c9f_3 = local_t2p_l633_e0a42c7c9f_3._value if not local_t2p_l633_e0a42c7c9f_3._state else local_t2p_l633_e0a42c7c9f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_12d127e778, unit_51fda80c043a, unit_8372636341b8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_12d127e778:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_12d127e778 = True
    try:
        value_5 = local_t2p_l633_e0a42c7c9f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l630_3cf3c6f06c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l631_a651988f89_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l633_e0a42c7c9f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_e300a46346(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_236583a6bf = False
def fn____npm_cache_packages_e149b34141797f1bdf_236583a6bf(state, local_t2p_l898_3a443874b5_0, local_t2p_l899_4fde799f57_1, local_t2p_l900_89fe1ccc52_2, local_t2p_l901_5009d65922_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_236583a6bf"
    if not _by_value:
        local_t2p_l898_3a443874b5_0 = local_t2p_l898_3a443874b5_0._value if not local_t2p_l898_3a443874b5_0._state else local_t2p_l898_3a443874b5_0.get()
        local_t2p_l899_4fde799f57_1 = local_t2p_l899_4fde799f57_1._value if not local_t2p_l899_4fde799f57_1._state else local_t2p_l899_4fde799f57_1.get()
        local_t2p_l901_5009d65922_3 = local_t2p_l901_5009d65922_3._value if not local_t2p_l901_5009d65922_3._state else local_t2p_l901_5009d65922_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_236583a6bf, unit_51fda80c043a, unit_f63d3f466c78
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_236583a6bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_0 as unit_f63d3f466c78
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_236583a6bf = True
    try:
        value_5 = local_t2p_l901_5009d65922_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l898_3a443874b5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l899_4fde799f57_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l901_5009d65922_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l901_5009d65922_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l901_5009d65922_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l901_5009d65922_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_aa225d96a6(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cda7358dc2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cda7358dc2(state, local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cda7358dc2"
    if not _by_value:
        local_t2p_l1029_2426763fb3_3 = local_t2p_l1029_2426763fb3_3._value if not local_t2p_l1029_2426763fb3_3._state else local_t2p_l1029_2426763fb3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cda7358dc2, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cda7358dc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cda7358dc2 = True
    try:
        value_5 = local_t2p_l1029_2426763fb3_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2565e951c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2565e951c6(state, local_t2p_l1571_b53a56d587_0, local_t2p_l1572_4daf635c62_1, local_t2p_l1573_d074ebd4a5_2, local_t2p_l1574_538c9becae_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2565e951c6"
    if not _by_value:
        local_t2p_l1571_b53a56d587_0 = local_t2p_l1571_b53a56d587_0._value if not local_t2p_l1571_b53a56d587_0._state else local_t2p_l1571_b53a56d587_0.get()
        local_t2p_l1572_4daf635c62_1 = local_t2p_l1572_4daf635c62_1._value if not local_t2p_l1572_4daf635c62_1._state else local_t2p_l1572_4daf635c62_1.get()
        local_t2p_l1574_538c9becae_3 = local_t2p_l1574_538c9becae_3._value if not local_t2p_l1574_538c9becae_3._state else local_t2p_l1574_538c9becae_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2565e951c6, unit_51fda80c043a, unit_edb8ce5ab22d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2565e951c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_3 as unit_edb8ce5ab22d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2565e951c6 = True
    try:
        value_5 = local_t2p_l1574_538c9becae_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1571_b53a56d587_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1572_4daf635c62_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1574_538c9becae_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1574_538c9becae_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1574_538c9becae_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1574_538c9becae_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_430fffe22c = False
def fn____npm_cache_packages_e149b34141797f1bdf_430fffe22c(state, local_t2p_l1598_3960fbc2a8_0, local_t2p_l1599_184872641d_1, local_t2p_l1600_5e2900c696_2, local_t2p_l1601_90253dd017_3, local_t2p_l1602_96c3d7e989_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_430fffe22c"
    if not _by_value:
        local_t2p_l1598_3960fbc2a8_0 = local_t2p_l1598_3960fbc2a8_0._value if not local_t2p_l1598_3960fbc2a8_0._state else local_t2p_l1598_3960fbc2a8_0.get()
        local_t2p_l1599_184872641d_1 = local_t2p_l1599_184872641d_1._value if not local_t2p_l1599_184872641d_1._state else local_t2p_l1599_184872641d_1.get()
        local_t2p_l1600_5e2900c696_2 = local_t2p_l1600_5e2900c696_2._value if not local_t2p_l1600_5e2900c696_2._state else local_t2p_l1600_5e2900c696_2.get()
        local_t2p_l1602_96c3d7e989_4 = local_t2p_l1602_96c3d7e989_4._value if not local_t2p_l1602_96c3d7e989_4._state else local_t2p_l1602_96c3d7e989_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_430fffe22c, unit_2e1e15b8e991, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_430fffe22c:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_430fffe22c = True
    try:
        value_6 = local_t2p_l1598_3960fbc2a8_0
        value_7 = local_t2p_l1602_96c3d7e989_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1599_184872641d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1600_5e2900c696_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1602_96c3d7e989_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l1602_96c3d7e989_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_b5e01d76f2(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec46e0d013 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec46e0d013(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec46e0d013"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec46e0d013, unit_73e301235121, unit_78b5434cbb1f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec46e0d013:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec46e0d013 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:2786", "aggregateChecks", 1.0, "function aggregateChecks(schema) {\n    const agg = {};\n    const def = schema._zod.def;\n    // a format schema is its own first check, same rule as $ZodType init\n    const list = schema._zod.traits.has(\"$ZodCheck\")\n        ? [schema, ...(def.checks ?? [])]\n        : (def.checks ?? []);\n    for (const ch of list)\n        contributors[ch._zod.def.check]?.(agg, ch._zod.def);\n    // reconcile with the bag so third-party onattach contributions still land; first-party residue is never tighter than the fold, so merging it back is idempotent for one and additive for the other\n    const bag = schema._zod.bag;\n    if (bag.minimum !== undefined)\n        narrowMin(agg, \"minimum\", bag.minimum);\n    if (bag.exclusiveMinimum !== undefined)\n        narrowMin(agg, \"exclusiveMinimum\", bag.exclusiveMinimum);\n    if (bag.maximum !== undefined)\n        narrowMax(agg, \"maximum\", bag.maximum);\n    if (bag.exclusiveMaximum !== undefined)\n        narrowMax(agg, \"exclusiveMaximum\", bag.exclusiveMaximum);\n    if (bag.multipleOf !== undefined)\n        addDivisor(agg, bag.multipleOf);\n    if (bag.format !== undefined) {\n        agg.format ?? (agg.format = bag.format);\n        if (bag.format.includes(\"int\"))\n            agg.isInt = true;\n    }\n    if (bag.mime)\n        intersectMime(agg, bag.mime);\n    for (const pattern of bag.patterns ?? [])\n        addPattern(agg, pattern);\n    return agg;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2d96dda71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2d96dda71(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2d96dda71"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2d96dda71, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2d96dda71:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2d96dda71 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1130883b3e
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0e22b89f2c = False
def fn____npm_cache_packages_e149b34141797f1bdf_0e22b89f2c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0e22b89f2c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e22b89f2c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e22b89f2c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e22b89f2c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "intersectMime", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad8c121db0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad8c121db0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad8c121db0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad8c121db0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad8c121db0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad8c121db0 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "setFormat", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ce0f3a4c24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ce0f3a4c24(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce0f3a4c24"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce0f3a4c24, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce0f3a4c24:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce0f3a4c24 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "exactPattern", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4d03e1d43 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4d03e1d43(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4d03e1d43"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4d03e1d43, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4d03e1d43:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4d03e1d43 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "unknownProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_56f52102b1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_56f52102b1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_56f52102b1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_56f52102b1, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_56f52102b1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_56f52102b1 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "customProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_986576af42 = False
def fn____npm_cache_packages_e149b34141797f1bdf_986576af42(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_986576af42"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_986576af42, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_986576af42:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_986576af42 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "pendingRecords", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_12843830e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_12843830e7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_12843830e7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_12843830e7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_12843830e7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_12843830e7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "UNREPRESENTABLE_DEFAULT", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
