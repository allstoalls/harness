# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__e3872bfa9d = False
def fn_vendor_loader_src_config_isolate_ts_t2p__e3872bfa9d(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__e3872bfa9d"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
        local_t2p_l153_32630c5be0_3 = local_t2p_l153_32630c5be0_3._value if not local_t2p_l153_32630c5be0_3._state else local_t2p_l153_32630c5be0_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e3872bfa9d, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e3872bfa9d:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e3872bfa9d = True
    try:
        value_5 = local_t2p_l150_e87f8ce08f_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l151_9fc4f6207a_1
        value_8 = local_t2p_l153_32630c5be0_3
        value_9 = _Cell(value_8)
        value_10 = unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__710699dac9(state, value_6, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45(state, local_t2p_l297_2848b409cc_0, local_t2p_l298_485020c907_1, local_t2p_l299_75376850f1_2, local_t2p_l300_5837fcac6d_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45"
    if not _by_value:
        local_t2p_l297_2848b409cc_0 = local_t2p_l297_2848b409cc_0._value if not local_t2p_l297_2848b409cc_0._state else local_t2p_l297_2848b409cc_0.get()
        local_t2p_l298_485020c907_1 = local_t2p_l298_485020c907_1._value if not local_t2p_l298_485020c907_1._state else local_t2p_l298_485020c907_1.get()
        local_t2p_l299_75376850f1_2 = local_t2p_l299_75376850f1_2._value if not local_t2p_l299_75376850f1_2._state else local_t2p_l299_75376850f1_2.get()
        local_t2p_l300_5837fcac6d_3 = local_t2p_l300_5837fcac6d_3._value if not local_t2p_l300_5837fcac6d_3._state else local_t2p_l300_5837fcac6d_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45, unit_5e7fb6711d90, unit_978244ecfe9e, unit_a28d0c353178, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_3 as unit_5e7fb6711d90
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45 = True
    try:
        value_5 = local_t2p_l300_5837fcac6d_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:5225:5359:forIn", True)
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l300_5837fcac6d_3
            value_9 = local_t2p_l297_2848b409cc_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l298_485020c907_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l299_75376850f1_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__d0c11da06e(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__d0c11da06e, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__d0c11da06e), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l300_5837fcac6d_3
            value_26 = local_t2p_l297_2848b409cc_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l298_485020c907_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l299_75376850f1_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40, invoke, clone, state._function_code(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727(state, local_t2p_l363_609a962c3d_0, local_t2p_l364_986e6144f4_1, local_t2p_l365_dc11485d25_2, local_t2p_l366_a68c10f84e_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727"
    if not _by_value:
        local_t2p_l363_609a962c3d_0 = local_t2p_l363_609a962c3d_0._value if not local_t2p_l363_609a962c3d_0._state else local_t2p_l363_609a962c3d_0.get()
        local_t2p_l364_986e6144f4_1 = local_t2p_l364_986e6144f4_1._value if not local_t2p_l364_986e6144f4_1._state else local_t2p_l364_986e6144f4_1.get()
        local_t2p_l365_dc11485d25_2 = local_t2p_l365_dc11485d25_2._value if not local_t2p_l365_dc11485d25_2._state else local_t2p_l365_dc11485d25_2.get()
        local_t2p_l366_a68c10f84e_3 = local_t2p_l366_a68c10f84e_3._value if not local_t2p_l366_a68c10f84e_3._state else local_t2p_l366_a68c10f84e_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727 = True
    try:
        value_5 = local_t2p_l366_a68c10f84e_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "impl_4587", True)
        local_t2p_l367_14d9630820_6 = value_6
        value_8 = "isolate"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        local_t2p_l368_362cc58a57_9 = value_9
        value_11 = local_t2p_l366_a68c10f84e_3
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, "symbol2_4526", True)
        local_t2p_l369_94f30f14f9_12 = value_12
        value_14 = local_t2p_l367_14d9630820_6
        value_15 = local_t2p_l368_362cc58a57_9
        value_16 = local_t2p_l369_94f30f14f9_12
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_14, value_15, value_16, True, True)
        value_18 = local_t2p_l369_94f30f14f9_12
        value_19 = value_18
        value_20 = value_19
        value_21 = local_t2p_l366_a68c10f84e_3
        value_22 = local_t2p_l363_609a962c3d_0
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l364_986e6144f4_1
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l365_dc11485d25_2
        value_27 = _Cell(value_26)
        def value_28(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture1._value if not capture1._state else capture1.get()
                value_33 = _Cell(value_32)
                value_34 = capture2._value if not capture2._state else capture2.get()
                value_35 = _Cell(value_34)
                return value_28(value_31, value_33, value_35)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36), (state, capture0, capture1, capture2,))
        value_36 = value_28(value_23, value_25, value_27)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ab2e800fc5 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ab2e800fc5(state, local_t2p_l422_e0d8907585_0, local_t2p_l423_fc274b76e1_1, local_t2p_l424_7b20a309d4_2, local_t2p_l425_ecf64a3b95_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ab2e800fc5"
    if not _by_value:
        local_t2p_l422_e0d8907585_0 = local_t2p_l422_e0d8907585_0._value if not local_t2p_l422_e0d8907585_0._state else local_t2p_l422_e0d8907585_0.get()
        local_t2p_l423_fc274b76e1_1 = local_t2p_l423_fc274b76e1_1._value if not local_t2p_l423_fc274b76e1_1._state else local_t2p_l423_fc274b76e1_1.get()
        local_t2p_l424_7b20a309d4_2 = local_t2p_l424_7b20a309d4_2._value if not local_t2p_l424_7b20a309d4_2._state else local_t2p_l424_7b20a309d4_2.get()
        local_t2p_l425_ecf64a3b95_3 = local_t2p_l425_ecf64a3b95_3._value if not local_t2p_l425_ecf64a3b95_3._state else local_t2p_l425_ecf64a3b95_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ab2e800fc5, unit_4e9905632483, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ab2e800fc5:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ab2e800fc5 = True
    try:
        value_5 = local_t2p_l425_ecf64a3b95_3
        value_6 = local_t2p_l425_ecf64a3b95_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "symbol2_4526", value_7, True)
        value_9 = local_t2p_l425_ecf64a3b95_3
        value_10 = local_t2p_l422_e0d8907585_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l423_fc274b76e1_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l424_7b20a309d4_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__9fa13e2f14(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__9fa13e2f14, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__9fa13e2f14), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ef6b2728a8 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ef6b2728a8(state, local_t2p_l474_1c07885d0b_0, local_t2p_l475_7e914a0058_1, local_t2p_l476_ffeb3cef7b_2, local_t2p_l477_c38470c0d3_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ef6b2728a8"
    if not _by_value:
        local_t2p_l474_1c07885d0b_0 = local_t2p_l474_1c07885d0b_0._value if not local_t2p_l474_1c07885d0b_0._state else local_t2p_l474_1c07885d0b_0.get()
        local_t2p_l475_7e914a0058_1 = local_t2p_l475_7e914a0058_1._value if not local_t2p_l475_7e914a0058_1._state else local_t2p_l475_7e914a0058_1.get()
        local_t2p_l476_ffeb3cef7b_2 = local_t2p_l476_ffeb3cef7b_2._value if not local_t2p_l476_ffeb3cef7b_2._state else local_t2p_l476_ffeb3cef7b_2.get()
        local_t2p_l477_c38470c0d3_3 = local_t2p_l477_c38470c0d3_3._value if not local_t2p_l477_c38470c0d3_3._state else local_t2p_l477_c38470c0d3_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ef6b2728a8, unit_a28d0c353178, unit_d7066306e858
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ef6b2728a8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_6 as unit_d7066306e858
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ef6b2728a8 = True
    try:
        value_5 = local_t2p_l477_c38470c0d3_3
        value_6 = local_t2p_l477_c38470c0d3_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = local_t2p_l474_1c07885d0b_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l475_7e914a0058_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l476_ffeb3cef7b_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8, invoke, clone, state._function_code(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02(state, local_t2p_l662_a458eb8ed8_0, local_t2p_l663_97fcd78a94_1, local_t2p_l664_0e5f0726fa_2, local_t2p_l665_f03452befc_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02"
    if not _by_value:
        local_t2p_l662_a458eb8ed8_0 = local_t2p_l662_a458eb8ed8_0._value if not local_t2p_l662_a458eb8ed8_0._state else local_t2p_l662_a458eb8ed8_0.get()
        local_t2p_l663_97fcd78a94_1 = local_t2p_l663_97fcd78a94_1._value if not local_t2p_l663_97fcd78a94_1._state else local_t2p_l663_97fcd78a94_1.get()
        local_t2p_l664_0e5f0726fa_2 = local_t2p_l664_0e5f0726fa_2._value if not local_t2p_l664_0e5f0726fa_2._state else local_t2p_l664_0e5f0726fa_2.get()
        local_t2p_l665_f03452befc_3 = local_t2p_l665_f03452befc_3._value if not local_t2p_l665_f03452befc_3._state else local_t2p_l665_f03452befc_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02, unit_a28d0c353178, unit_acda9812ac6f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02 = True
    try:
        value_5 = local_t2p_l665_f03452befc_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "name_3370", "name", False, True)
        value_7 = local_t2p_l665_f03452befc_3
        value_8 = local_t2p_l662_a458eb8ed8_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l663_97fcd78a94_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l664_0e5f0726fa_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__98bce1944d(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__98bce1944d, invoke, clone, state._function_code(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__98bce1944d), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9c8ce1febb = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9c8ce1febb(state, local_t2p_l679_59386d15de_0, local_t2p_l680_60d4bff0cf_1, local_t2p_l681_68a5fc9c41_2, local_t2p_l682_ba80ab6d2f_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9c8ce1febb"
    if not _by_value:
        local_t2p_l679_59386d15de_0 = local_t2p_l679_59386d15de_0._value if not local_t2p_l679_59386d15de_0._state else local_t2p_l679_59386d15de_0.get()
        local_t2p_l680_60d4bff0cf_1 = local_t2p_l680_60d4bff0cf_1._value if not local_t2p_l680_60d4bff0cf_1._state else local_t2p_l680_60d4bff0cf_1.get()
        local_t2p_l681_68a5fc9c41_2 = local_t2p_l681_68a5fc9c41_2._value if not local_t2p_l681_68a5fc9c41_2._state else local_t2p_l681_68a5fc9c41_2.get()
        local_t2p_l682_ba80ab6d2f_3 = local_t2p_l682_ba80ab6d2f_3._value if not local_t2p_l682_ba80ab6d2f_3._state else local_t2p_l682_ba80ab6d2f_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9c8ce1febb, unit_a28d0c353178, unit_d7066306e858
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9c8ce1febb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_6 as unit_d7066306e858
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9c8ce1febb = True
    try:
        value_5 = local_t2p_l682_ba80ab6d2f_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "name_3370", "name", False, True)
        value_7 = local_t2p_l682_ba80ab6d2f_3
        value_8 = local_t2p_l679_59386d15de_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l680_60d4bff0cf_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l681_68a5fc9c41_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e, invoke, clone, state._function_code(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9bc0312bc5 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9bc0312bc5(state, local_t2p_l715_cfe8407563_0, local_t2p_l716_627dc18c6e_1, local_t2p_l717_52e2ccf3b4_2, local_t2p_l718_7619bdef54_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9bc0312bc5"
    if not _by_value:
        local_t2p_l715_cfe8407563_0 = local_t2p_l715_cfe8407563_0._value if not local_t2p_l715_cfe8407563_0._state else local_t2p_l715_cfe8407563_0.get()
        local_t2p_l716_627dc18c6e_1 = local_t2p_l716_627dc18c6e_1._value if not local_t2p_l716_627dc18c6e_1._state else local_t2p_l716_627dc18c6e_1.get()
        local_t2p_l717_52e2ccf3b4_2 = local_t2p_l717_52e2ccf3b4_2._value if not local_t2p_l717_52e2ccf3b4_2._state else local_t2p_l717_52e2ccf3b4_2.get()
        local_t2p_l718_7619bdef54_3 = local_t2p_l718_7619bdef54_3._value if not local_t2p_l718_7619bdef54_3._state else local_t2p_l718_7619bdef54_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9bc0312bc5, unit_22d61b347086, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9bc0312bc5:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9bc0312bc5 = True
    try:
        value_5 = local_t2p_l718_7619bdef54_3
        value_6 = local_t2p_l718_7619bdef54_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "name_3072", value_7, True)
        value_9 = local_t2p_l718_7619bdef54_3
        value_10 = local_t2p_l715_cfe8407563_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l716_627dc18c6e_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l717_52e2ccf3b4_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__f0337c882f(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__f0337c882f, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__f0337c882f), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__2128031757 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__2128031757(state, local_t2p_l731_e461b371ea_0, local_t2p_l732_e28acc78b3_1, local_t2p_l733_6213e045f8_2, local_t2p_l734_5594816b35_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__2128031757"
    if not _by_value:
        local_t2p_l731_e461b371ea_0 = local_t2p_l731_e461b371ea_0._value if not local_t2p_l731_e461b371ea_0._state else local_t2p_l731_e461b371ea_0.get()
        local_t2p_l732_e28acc78b3_1 = local_t2p_l732_e28acc78b3_1._value if not local_t2p_l732_e28acc78b3_1._state else local_t2p_l732_e28acc78b3_1.get()
        local_t2p_l733_6213e045f8_2 = local_t2p_l733_6213e045f8_2._value if not local_t2p_l733_6213e045f8_2._state else local_t2p_l733_6213e045f8_2.get()
        local_t2p_l734_5594816b35_3 = local_t2p_l734_5594816b35_3._value if not local_t2p_l734_5594816b35_3._state else local_t2p_l734_5594816b35_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2128031757, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b9779561961f, unit_d7066306e858, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2128031757:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_6 as unit_d7066306e858
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2128031757 = True
    try:
        value_5 = local_t2p_l734_5594816b35_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l735_f2e3b34d93_6 = value_6
        value_8 = local_t2p_l735_f2e3b34d93_6
        value_9 = "keys"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l736_ceda6febf0_11 = value_11
        value_13 = local_t2p_l735_f2e3b34d93_6
        value_14 = local_t2p_l736_ceda6febf0_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l737_ae3796d40f_15 = value_15
        value_17 = local_t2p_l737_ae3796d40f_15
        value_18 = local_t2p_l735_f2e3b34d93_6
        value_19 = local_t2p_l736_ceda6febf0_11
        def value_20():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_20()
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e), (state, ))
        value_21 = value_20()
        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_isolate_ts:343", "normalizeRecord", 1.0, "", True, True, value_21, True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = local_t2p_l734_5594816b35_3
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_24, "entry_2917", True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "options", True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "isolate", True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l738_fd51c84d26_29 = _Cell(value_29)
        value_31 = local_t2p_l738_fd51c84d26_29
        value_32 = value_31
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_32, "normalizeRecord", True, True)
        local_t2p_l739_4aee615c49_33 = value_33
        value_35 = local_t2p_l739_4aee615c49_33
        value_36 = value_35.tag
        value_37 = value_36 == 0
        value_38 = value_37
        if not value_37:
            value_39 = local_t2p_l739_4aee615c49_33
            value_40 = value_39.tag
            value_41 = value_40 == 1
            value_38 = value_41
        if value_38:
            value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l740_230f100a43_43 = value_43
            value_45 = local_t2p_l740_230f100a43_43
            value_46 = value_45
            value_42 = value_46
        else:
            value_47 = local_t2p_l739_4aee615c49_33
            value_42 = value_47
        value_48 = value_42
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l741_e8080ec6eb_50 = _Cell(value_50)
        value_52 = local_t2p_l741_e8080ec6eb_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_53, True)
        value_55 = value_54
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_55, True)
        value_57 = local_t2p_l734_5594816b35_3
        value_58 = local_t2p_l731_e461b371ea_0
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l732_e28acc78b3_1
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l733_6213e045f8_2
        value_63 = _Cell(value_62)
        def value_64(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                value_67 = _Cell(value_66)
                value_68 = capture1._value if not capture1._state else capture1.get()
                value_69 = _Cell(value_68)
                value_70 = capture2._value if not capture2._state else capture2.get()
                value_71 = _Cell(value_70)
                return value_64(value_67, value_69, value_71)
            return _Function(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91, invoke, clone, state._function_code(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91), (state, capture0, capture1, capture2,))
        value_72 = value_64(value_59, value_61, value_63)
        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_72, True)
        return None
    except _Return as returned:
        return returned.value
