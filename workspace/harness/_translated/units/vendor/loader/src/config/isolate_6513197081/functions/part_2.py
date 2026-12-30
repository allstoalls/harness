# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b7a26777fd = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b7a26777fd(state, local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, local_t2p_l268_7121389634_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b7a26777fd"
    if not _by_value:
        local_t2p_l265_b22032509d_0 = local_t2p_l265_b22032509d_0._value if not local_t2p_l265_b22032509d_0._state else local_t2p_l265_b22032509d_0.get()
        local_t2p_l266_fee92970db_1 = local_t2p_l266_fee92970db_1._value if not local_t2p_l266_fee92970db_1._state else local_t2p_l266_fee92970db_1.get()
        local_t2p_l267_652bd99482_2 = local_t2p_l267_652bd99482_2._value if not local_t2p_l267_652bd99482_2._state else local_t2p_l267_652bd99482_2.get()
        local_t2p_l268_7121389634_3 = local_t2p_l268_7121389634_3._value if not local_t2p_l268_7121389634_3._state else local_t2p_l268_7121389634_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b7a26777fd, unit_1ff4e8910549, unit_a28d0c353178, unit_a3f5c78ce292, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b7a26777fd:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b7a26777fd = True
    try:
        value_5 = local_t2p_l268_7121389634_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l268_7121389634_3
            value_9 = local_t2p_l265_b22032509d_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l266_fee92970db_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l267_652bd99482_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__65e25d84f0(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__65e25d84f0, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__65e25d84f0), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l268_7121389634_3
            value_26 = local_t2p_l265_b22032509d_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l266_fee92970db_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l267_652bd99482_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__4123736a0f = False
def fn_vendor_loader_src_config_isolate_ts_t2p__4123736a0f(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__4123736a0f"
    if not _by_value:
        local_t2p_l398_6356d2a8f4_0 = local_t2p_l398_6356d2a8f4_0._value if not local_t2p_l398_6356d2a8f4_0._state else local_t2p_l398_6356d2a8f4_0.get()
        local_t2p_l399_3667e9a70a_1 = local_t2p_l399_3667e9a70a_1._value if not local_t2p_l399_3667e9a70a_1._state else local_t2p_l399_3667e9a70a_1.get()
        local_t2p_l400_502dc902b0_2 = local_t2p_l400_502dc902b0_2._value if not local_t2p_l400_502dc902b0_2._state else local_t2p_l400_502dc902b0_2.get()
        local_t2p_l401_708029a851_3 = local_t2p_l401_708029a851_3._value if not local_t2p_l401_708029a851_3._state else local_t2p_l401_708029a851_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4123736a0f, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4123736a0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4123736a0f = True
    try:
        value_5 = local_t2p_l401_708029a851_3
        value_6 = local_t2p_l401_708029a851_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "entry_2917", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "reflect", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "store", True)
        value_11 = local_t2p_l401_708029a851_3
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, "symbol1_4517", True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_12, True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_13, True)
        value_15 = local_t2p_l401_708029a851_3
        value_16 = local_t2p_l398_6356d2a8f4_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l399_3667e9a70a_1
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l400_502dc902b0_2
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__263e9d8a8d(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                return value_22(value_25, value_27, value_29)
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__263e9d8a8d, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__263e9d8a8d), (state, capture0, capture1, capture2,))
        value_30 = value_22(value_17, value_19, value_21)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9a2e5cfa5e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9a2e5cfa5e(state, local_t2p_l579_5663c96628_0, local_t2p_l580_2e3b90f1e5_1, local_t2p_l581_a21ccbd132_2, local_t2p_l582_9d7e92cd4c_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9a2e5cfa5e"
    if not _by_value:
        local_t2p_l579_5663c96628_0 = local_t2p_l579_5663c96628_0._value if not local_t2p_l579_5663c96628_0._state else local_t2p_l579_5663c96628_0.get()
        local_t2p_l580_2e3b90f1e5_1 = local_t2p_l580_2e3b90f1e5_1._value if not local_t2p_l580_2e3b90f1e5_1._state else local_t2p_l580_2e3b90f1e5_1.get()
        local_t2p_l581_a21ccbd132_2 = local_t2p_l581_a21ccbd132_2._value if not local_t2p_l581_a21ccbd132_2._state else local_t2p_l581_a21ccbd132_2.get()
        local_t2p_l582_9d7e92cd4c_3 = local_t2p_l582_9d7e92cd4c_3._value if not local_t2p_l582_9d7e92cd4c_3._state else local_t2p_l582_9d7e92cd4c_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9a2e5cfa5e, unit_a28d0c353178, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9a2e5cfa5e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9a2e5cfa5e = True
    try:
        value_5 = local_t2p_l582_9d7e92cd4c_3
        value_6 = local_t2p_l582_9d7e92cd4c_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "impl_3645", value_7, True)
        value_9 = local_t2p_l582_9d7e92cd4c_3
        value_10 = local_t2p_l579_5663c96628_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l580_2e3b90f1e5_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l581_a21ccbd132_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__1fed89e6dc(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__1fed89e6dc, invoke, clone, state._function_code(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__1fed89e6dc), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__3cf9972330 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__3cf9972330(state, local_t2p_l592_8741627745_0, local_t2p_l593_49880a0aff_1, local_t2p_l594_2eb9e74e20_2, local_t2p_l595_702cd2a90c_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__3cf9972330"
    if not _by_value:
        local_t2p_l592_8741627745_0 = local_t2p_l592_8741627745_0._value if not local_t2p_l592_8741627745_0._state else local_t2p_l592_8741627745_0.get()
        local_t2p_l593_49880a0aff_1 = local_t2p_l593_49880a0aff_1._value if not local_t2p_l593_49880a0aff_1._state else local_t2p_l593_49880a0aff_1.get()
        local_t2p_l594_2eb9e74e20_2 = local_t2p_l594_2eb9e74e20_2._value if not local_t2p_l594_2eb9e74e20_2._state else local_t2p_l594_2eb9e74e20_2.get()
        local_t2p_l595_702cd2a90c_3 = local_t2p_l595_702cd2a90c_3._value if not local_t2p_l595_702cd2a90c_3._state else local_t2p_l595_702cd2a90c_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3cf9972330, unit_a28d0c353178, unit_acda9812ac6f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3cf9972330:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3cf9972330 = True
    try:
        value_5 = local_t2p_l595_702cd2a90c_3
        value_6 = local_t2p_l595_702cd2a90c_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "symbol_3589", value_7, True)
        value_9 = local_t2p_l595_702cd2a90c_3
        value_10 = local_t2p_l592_8741627745_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l593_49880a0aff_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l594_2eb9e74e20_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__6e979dbba4(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__6e979dbba4, invoke, clone, state._function_code(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__6e979dbba4), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc = False
def fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc(state, local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc"
    if not _by_value:
        local_t2p_l746_59fb67cb5d_0 = local_t2p_l746_59fb67cb5d_0._value if not local_t2p_l746_59fb67cb5d_0._state else local_t2p_l746_59fb67cb5d_0.get()
        local_t2p_l747_6887dac200_1 = local_t2p_l747_6887dac200_1._value if not local_t2p_l747_6887dac200_1._state else local_t2p_l747_6887dac200_1.get()
        local_t2p_l748_c69dc87999_2 = local_t2p_l748_c69dc87999_2._value if not local_t2p_l748_c69dc87999_2._state else local_t2p_l748_c69dc87999_2.get()
        local_t2p_l749_43b5bcfde9_3 = local_t2p_l749_43b5bcfde9_3._value if not local_t2p_l749_43b5bcfde9_3._state else local_t2p_l749_43b5bcfde9_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc, unit_85a185a4b744, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc = True
    try:
        value_5 = local_t2p_l749_43b5bcfde9_3
        value_6 = local_t2p_l749_43b5bcfde9_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "newMap_2985", value_7, True)
        value_9 = local_t2p_l749_43b5bcfde9_3
        value_10 = local_t2p_l746_59fb67cb5d_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l747_6887dac200_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l748_c69dc87999_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__a7422f409f(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__a7422f409f, invoke, clone, state._function_code(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__a7422f409f), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value
