# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_7528c15817 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7528c15817(state, local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, local_t2p_l228_6a7fb1bc94_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7528c15817"
    if not _by_value:
        local_t2p_l226_6c9e9c148d_0 = local_t2p_l226_6c9e9c148d_0._value if not local_t2p_l226_6c9e9c148d_0._state else local_t2p_l226_6c9e9c148d_0.get()
        local_t2p_l227_2d4d13c241_1 = local_t2p_l227_2d4d13c241_1._value if not local_t2p_l227_2d4d13c241_1._state else local_t2p_l227_2d4d13c241_1.get()
        local_t2p_l228_6a7fb1bc94_2 = local_t2p_l228_6a7fb1bc94_2._value if not local_t2p_l228_6a7fb1bc94_2._state else local_t2p_l228_6a7fb1bc94_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7528c15817, unit_0c8101eb7a9e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7528c15817:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7528c15817 = True
    try:
        value_4 = local_t2p_l228_6a7fb1bc94_2
        value_5 = local_t2p_l228_6a7fb1bc94_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "ctx_1122", value_6, True)
        value_8 = local_t2p_l228_6a7fb1bc94_2
        value_9 = local_t2p_l226_6c9e9c148d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l227_2d4d13c241_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_a71ff3419f(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_a71ff3419f, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_a71ff3419f), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_321930a583 = False
def fn____npm_cache_packages_e149b34141797f1bdf_321930a583(state, local_t2p_l272_de3e04135b_0, local_t2p_l273_599ca134c8_1, local_t2p_l274_814c01004e_2, local_t2p_l275_13f950b6f8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_321930a583"
    if not _by_value:
        local_t2p_l272_de3e04135b_0 = local_t2p_l272_de3e04135b_0._value if not local_t2p_l272_de3e04135b_0._state else local_t2p_l272_de3e04135b_0.get()
        local_t2p_l273_599ca134c8_1 = local_t2p_l273_599ca134c8_1._value if not local_t2p_l273_599ca134c8_1._state else local_t2p_l273_599ca134c8_1.get()
        local_t2p_l275_13f950b6f8_3 = local_t2p_l275_13f950b6f8_3._value if not local_t2p_l275_13f950b6f8_3._state else local_t2p_l275_13f950b6f8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_321930a583, unit_51fda80c043a, unit_64e3f6c26f55
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_321930a583:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_321930a583 = True
    try:
        value_5 = local_t2p_l275_13f950b6f8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l272_de3e04135b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l273_599ca134c8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l275_13f950b6f8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_a238a83ae5(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74c329cc52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74c329cc52(state, local_t2p_l427_7597dba74e_0, local_t2p_l428_bb839307d8_1, local_t2p_l429_566fb868c4_2, local_t2p_l430_688a88d892_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74c329cc52"
    if not _by_value:
        local_t2p_l430_688a88d892_3 = local_t2p_l430_688a88d892_3._value if not local_t2p_l430_688a88d892_3._state else local_t2p_l430_688a88d892_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74c329cc52, unit_ac73ed8aef22, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74c329cc52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74c329cc52 = True
    try:
        value_5 = local_t2p_l430_688a88d892_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2):
                return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_27211083bf(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_27211083bf, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_27211083bf), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 3.0, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d06b573e3b = False
def fn____npm_cache_packages_e149b34141797f1bdf_d06b573e3b(state, local_t2p_l477_c38470c0d3_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d06b573e3b"
    if not _by_value:
        local_t2p_l477_c38470c0d3_0 = local_t2p_l477_c38470c0d3_0._value if not local_t2p_l477_c38470c0d3_0._state else local_t2p_l477_c38470c0d3_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d06b573e3b, unit_0c8101eb7a9e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d06b573e3b:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d06b573e3b = True
    try:
        value_2 = local_t2p_l477_c38470c0d3_0
        value_3 = local_t2p_l477_c38470c0d3_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "value_5566", value_4, True)
        value_6 = local_t2p_l477_c38470c0d3_0
        def value_7():
            def invoke(argument0):
                return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_fd23965f65(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_fd23965f65, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_fd23965f65), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fc36d9c395 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fc36d9c395(state, local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1, local_t2p_l522_60f1e343f3_2, local_t2p_l523_dc52ff6926_3, local_t2p_l524_fe15ee999e_4, local_t2p_l525_a3d70e171d_5, local_t2p_l526_573d1a5220_6, local_t2p_l527_e0c5459c24_7, local_t2p_l528_c499f3437c_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fc36d9c395"
    if not _by_value:
        local_t2p_l520_24a0ed1c81_0 = local_t2p_l520_24a0ed1c81_0._value if not local_t2p_l520_24a0ed1c81_0._state else local_t2p_l520_24a0ed1c81_0.get()
        local_t2p_l521_fb7dbd9e24_1 = local_t2p_l521_fb7dbd9e24_1._value if not local_t2p_l521_fb7dbd9e24_1._state else local_t2p_l521_fb7dbd9e24_1.get()
        local_t2p_l525_a3d70e171d_5 = local_t2p_l525_a3d70e171d_5._value if not local_t2p_l525_a3d70e171d_5._state else local_t2p_l525_a3d70e171d_5.get()
        local_t2p_l526_573d1a5220_6 = local_t2p_l526_573d1a5220_6._value if not local_t2p_l526_573d1a5220_6._state else local_t2p_l526_573d1a5220_6.get()
        local_t2p_l527_e0c5459c24_7 = local_t2p_l527_e0c5459c24_7._value if not local_t2p_l527_e0c5459c24_7._state else local_t2p_l527_e0c5459c24_7.get()
        local_t2p_l528_c499f3437c_8 = local_t2p_l528_c499f3437c_8._value if not local_t2p_l528_c499f3437c_8._state else local_t2p_l528_c499f3437c_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc36d9c395, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc36d9c395:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc36d9c395 = True
    try:
        value_10 = local_t2p_l520_24a0ed1c81_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l525_a3d70e171d_5
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l526_573d1a5220_6
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l527_e0c5459c24_7
        value_18 = _Cell(value_17)
        def value_19():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_19()
            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a), (state, ))
        value_20 = value_19()
        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_parse_js:217", "finalizeParams", 2.0, "function finalizeParams(callee, params) {\n    return { callee: params?.callee ?? callee, Err: params?.Err };\n}", True, True, value_20, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = local_t2p_l521_fb7dbd9e24_1
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l528_c499f3437c_8
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_25, value_27], 2)
        local_t2p_l529_e1ecbfe862_28 = _Cell(value_28)
        value_30 = local_t2p_l529_e1ecbfe862_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_31, "finalizeParams", True, True)
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_14, value_16, value_18, value_33], 4)
        local_t2p_l530_ba9203539e_34 = _Cell(value_34)
        value_36 = local_t2p_l530_ba9203539e_34
        value_37 = value_36
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_37, "parse", True, True)
        return value_38
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ea1b9bdaf = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ea1b9bdaf(state, local_t2p_l617_d121c3d9aa_0, local_t2p_l618_d76d2823e2_1, local_t2p_l619_1075a75d17_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ea1b9bdaf"
    if not _by_value:
        local_t2p_l619_1075a75d17_2 = local_t2p_l619_1075a75d17_2._value if not local_t2p_l619_1075a75d17_2._state else local_t2p_l619_1075a75d17_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ea1b9bdaf, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ea1b9bdaf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ea1b9bdaf = True
    try:
        value_4 = local_t2p_l619_1075a75d17_2
        value_5 = local_t2p_l619_1075a75d17_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_40413071db = False
def fn____npm_cache_packages_e149b34141797f1bdf_40413071db(state, local_t2p_l697_7c5a81d2ed_0, local_t2p_l698_842daee19c_1, local_t2p_l699_7be156771c_2, local_t2p_l700_7aaa304b72_3, local_t2p_l701_5f794eb7c4_4, local_t2p_l702_aeca9e656a_5, local_t2p_l703_80f3c30de0_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_40413071db"
    if not _by_value:
        local_t2p_l697_7c5a81d2ed_0 = local_t2p_l697_7c5a81d2ed_0._value if not local_t2p_l697_7c5a81d2ed_0._state else local_t2p_l697_7c5a81d2ed_0.get()
        local_t2p_l701_5f794eb7c4_4 = local_t2p_l701_5f794eb7c4_4._value if not local_t2p_l701_5f794eb7c4_4._state else local_t2p_l701_5f794eb7c4_4.get()
        local_t2p_l702_aeca9e656a_5 = local_t2p_l702_aeca9e656a_5._value if not local_t2p_l702_aeca9e656a_5._state else local_t2p_l702_aeca9e656a_5.get()
        local_t2p_l703_80f3c30de0_6 = local_t2p_l703_80f3c30de0_6._value if not local_t2p_l703_80f3c30de0_6._state else local_t2p_l703_80f3c30de0_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_40413071db, unit_978244ecfe9e, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_40413071db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_40413071db = True
    try:
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_00effc7110
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "_safeParse", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l697_7c5a81d2ed_0
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l704_98633b8250_13 = _Cell(value_13)
        value_15 = local_t2p_l704_98633b8250_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_16, "_safeParse", True, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = local_t2p_l701_5f794eb7c4_4
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l702_aeca9e656a_5
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l703_80f3c30de0_6
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_20, value_22, value_24], 3)
        local_t2p_l705_e7f5534963_25 = _Cell(value_25)
        value_27 = local_t2p_l705_e7f5534963_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_28, "_safeParse(...)", True, True)
        return value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_caf8067a88 = False
def fn____npm_cache_packages_e149b34141797f1bdf_caf8067a88(state, local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_caf8067a88"
    if not _by_value:
        local_t2p_l737_ae3796d40f_0 = local_t2p_l737_ae3796d40f_0._value if not local_t2p_l737_ae3796d40f_0._state else local_t2p_l737_ae3796d40f_0.get()
        local_t2p_l738_fd51c84d26_1 = local_t2p_l738_fd51c84d26_1._value if not local_t2p_l738_fd51c84d26_1._state else local_t2p_l738_fd51c84d26_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_caf8067a88, unit_36bc92ef753e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_caf8067a88:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_caf8067a88 = True
    try:
        value_3 = local_t2p_l738_fd51c84d26_1
        value_4 = local_t2p_l738_fd51c84d26_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:7807:7811:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l738_fd51c84d26_1
        value_8 = local_t2p_l737_ae3796d40f_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2, invoke, clone, state._function_code(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bacc5498bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_bacc5498bd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bacc5498bd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bacc5498bd, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bacc5498bd:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bacc5498bd = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_09f586acf6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21a2b13c39 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21a2b13c39(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21a2b13c39"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21a2b13c39, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21a2b13c39:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21a2b13c39 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_parseAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
