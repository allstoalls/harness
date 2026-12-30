# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_48c2205b3f = False
def fn____npm_cache_packages_e149b34141797f1bdf_48c2205b3f(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_48c2205b3f"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_48c2205b3f, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_48c2205b3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_48c2205b3f = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_6 = "^[a-zA-Z0-9_-]{"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l4_683efe3e44_3
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_8, True)
        value_10 = "}$"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_9, value_11, True)
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l5_b0cb50bf84_15 = _Cell(value_15)
        value_17 = local_t2p_l5_b0cb50bf84_15
        value_18 = value_17
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_18, True)
        return value_19
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1(state, local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2, local_t2p_l107_4e12ac27c8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1"
    if not _by_value:
        local_t2p_l104_7e36effbcb_0 = local_t2p_l104_7e36effbcb_0._value if not local_t2p_l104_7e36effbcb_0._state else local_t2p_l104_7e36effbcb_0.get()
        local_t2p_l105_94afa48e74_1 = local_t2p_l105_94afa48e74_1._value if not local_t2p_l105_94afa48e74_1._state else local_t2p_l105_94afa48e74_1.get()
        local_t2p_l107_4e12ac27c8_3 = local_t2p_l107_4e12ac27c8_3._value if not local_t2p_l107_4e12ac27c8_3._state else local_t2p_l107_4e12ac27c8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1, unit_51fda80c043a, unit_f897812d1b32
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_9 as unit_f897812d1b32
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1 = True
    try:
        value_5 = local_t2p_l105_94afa48e74_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l107_4e12ac27c8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l104_7e36effbcb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l107_4e12ac27c8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_a8cc102c79(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
        local_t2p_l127_ca7e0756c7_1 = local_t2p_l127_ca7e0756c7_1._value if not local_t2p_l127_ca7e0756c7_1._state else local_t2p_l127_ca7e0756c7_1.get()
        local_t2p_l129_56603719a4_3 = local_t2p_l129_56603719a4_3._value if not local_t2p_l129_56603719a4_3._state else local_t2p_l129_56603719a4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, unit_51fda80c043a, unit_8426754d5d26
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_e as unit_8426754d5d26
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2 = True
    try:
        value_5 = local_t2p_l127_ca7e0756c7_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l129_56603719a4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l126_a538c967b7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l129_56603719a4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8426754d5d26.fn____npm_cache_packages_e149b34141797f1bdf_39ca3195c7(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2377a4c70b = False
def fn____npm_cache_packages_e149b34141797f1bdf_2377a4c70b(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2377a4c70b"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
        local_t2p_l135_096085a258_1 = local_t2p_l135_096085a258_1._value if not local_t2p_l135_096085a258_1._state else local_t2p_l135_096085a258_1.get()
        local_t2p_l137_81d478ef98_3 = local_t2p_l137_81d478ef98_3._value if not local_t2p_l137_81d478ef98_3._state else local_t2p_l137_81d478ef98_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2377a4c70b, unit_1f26d5d692bc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2377a4c70b:
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_2 as unit_1f26d5d692bc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2377a4c70b = True
    try:
        value_5 = local_t2p_l135_096085a258_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l137_81d478ef98_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l134_a802cd0be7_0
        value_10 = _Cell(value_9)
        value_11 = unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_c7847f6455(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa7912abfb = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa7912abfb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa7912abfb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa7912abfb, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa7912abfb:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa7912abfb = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f9f14ba0e4
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d96a22c0b = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d96a22c0b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d96a22c0b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d96a22c0b, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d96a22c0b:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d96a22c0b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a4e1996cbf
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c86c55e450 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c86c55e450(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c86c55e450"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c86c55e450, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c86c55e450:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c86c55e450 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "extendedDuration", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eed8f82ea8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eed8f82ea8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eed8f82ea8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eed8f82ea8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eed8f82ea8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eed8f82ea8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "browserEmail", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f525d64603 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f525d64603(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f525d64603"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f525d64603, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f525d64603:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f525d64603 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "mac", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_23a3799831 = False
def fn____npm_cache_packages_e149b34141797f1bdf_23a3799831(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_23a3799831"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_23a3799831, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_23a3799831:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_23a3799831 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cidrv4", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4cfad2423 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4cfad2423(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4cfad2423"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4cfad2423, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4cfad2423:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4cfad2423 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "md5_base64url", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
