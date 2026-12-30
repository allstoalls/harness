# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_b855d21ee8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b855d21ee8(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b855d21ee8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b855d21ee8, unit_8b34cb6ffd73, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b855d21ee8:
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b855d21ee8 = True
    try:
        value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_cba22acf36
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_4, "memo", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_607fa52725 = False
def fn____npm_cache_packages_e149b34141797f1bdf_607fa52725(state, local_t2p_l176_e12fe5541c_0, local_t2p_l177_6943ff4e80_1, local_t2p_l178_3fae759af4_2, local_t2p_l179_3f91bb9e57_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_607fa52725"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_3 = local_t2p_l179_3f91bb9e57_3._value if not local_t2p_l179_3f91bb9e57_3._state else local_t2p_l179_3f91bb9e57_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_607fa52725, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_607fa52725:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_607fa52725 = True
    try:
        value_5 = local_t2p_l179_3f91bb9e57_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "path", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l180_1b5db7117d_9 = value_9
            value_11 = local_t2p_l180_1b5db7117d_9
            value_12 = local_t2p_l179_3f91bb9e57_3
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_11, value_12, True)
            value_14 = local_t2p_l180_1b5db7117d_9
            value_15 = local_t2p_l179_3f91bb9e57_3
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "path", True)
            local_t2p_l181_d33c509333_16 = value_16
            value_18 = local_t2p_l181_d33c509333_16
            value_19 = "slice"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
            local_t2p_l182_cadb927072_21 = value_21
            value_23 = local_t2p_l181_d33c509333_16
            value_24 = local_t2p_l182_cadb927072_21
            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
            local_t2p_l183_c8ce4b4dfb_25 = value_25
            value_27 = local_t2p_l183_c8ce4b4dfb_25
            value_28 = local_t2p_l181_d33c509333_16
            value_29 = local_t2p_l182_cadb927072_21
            value_30 = _Vector([], 0)
            local_t2p_l184_b59a86a168_30 = _Cell(value_30)
            value_32 = local_t2p_l184_b59a86a168_30
            value_33 = value_32
            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_33, True)
            value_35 = value_34
            value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "path", value_35, True)
            value_37 = local_t2p_l180_1b5db7117d_9
            value_38 = value_37
            value_8 = value_38
        else:
            value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l185_cf50a3ed13_39 = value_39
            value_41 = local_t2p_l185_cf50a3ed13_39
            value_42 = local_t2p_l179_3f91bb9e57_3
            value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_41, value_42, True)
            value_44 = local_t2p_l185_cf50a3ed13_39
            value_45 = value_44
            value_8 = value_45
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3118a1a7db = False
def fn____npm_cache_packages_e149b34141797f1bdf_3118a1a7db(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3118a1a7db"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3118a1a7db, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3118a1a7db:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3118a1a7db = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "NONE", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b1271e1d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b1271e1d9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b1271e1d9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b1271e1d9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b1271e1d9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b1271e1d9 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "handoff", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
