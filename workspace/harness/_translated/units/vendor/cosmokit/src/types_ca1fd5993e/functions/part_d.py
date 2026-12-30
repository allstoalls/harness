# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09 = False
def fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2, local_t2p_l127_ca7e0756c7_3, local_t2p_l128_3a025aedb1_4, local_t2p_l129_56603719a4_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_3 = local_t2p_l127_ca7e0756c7_3._value if not local_t2p_l127_ca7e0756c7_3._state else local_t2p_l127_ca7e0756c7_3.get()
        local_t2p_l128_3a025aedb1_4 = local_t2p_l128_3a025aedb1_4._value if not local_t2p_l128_3a025aedb1_4._state else local_t2p_l128_3a025aedb1_4.get()
        local_t2p_l129_56603719a4_5 = local_t2p_l129_56603719a4_5._value if not local_t2p_l129_56603719a4_5._state else local_t2p_l129_56603719a4_5.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09, unit_05653589da61, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_8 as unit_05653589da61
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "compare", True, True)
        local_t2p_l130_57da4bd172_7 = value_7
        value_9 = local_t2p_l130_57da4bd172_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ancestors", False, True)
        local_t2p_l131_8161343142_12 = value_12
        value_14 = local_t2p_l130_57da4bd172_7
        value_15 = local_t2p_l129_56603719a4_5
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l131_8161343142_12
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l130_57da4bd172_7
        value_20 = _Cell(value_19)
        def value_21(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_05653589da61.fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                value_25 = capture1._value if not capture1._state else capture1.get()
                value_26 = _Cell(value_25)
                value_27 = capture2._value if not capture2._state else capture2.get()
                value_28 = _Cell(value_27)
                return value_21(value_24, value_26, value_28)
            return _Function(unit_05653589da61.fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca, invoke, clone, state._function_code(unit_05653589da61.fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca), (state, capture0, capture1, capture2,))
        value_29 = value_21(value_16, value_18, value_20)
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "compare", 2.0, "", True, True, value_29, True)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_30, True)
        value_32 = local_t2p_l131_8161343142_12
        value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_34 = _Vector([], 0)
        local_t2p_l132_5f21fb8a24_34 = _Cell(value_34)
        value_36 = local_t2p_l132_5f21fb8a24_34
        value_37 = value_36
        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_33, value_37, True)
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_38, True)
        value_40 = local_t2p_l130_57da4bd172_7
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_43 = local_t2p_l127_ca7e0756c7_3
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l128_3a025aedb1_4
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_44, value_46], 2)
        local_t2p_l133_93c8fd8dd5_47 = _Cell(value_47)
        value_49 = local_t2p_l133_93c8fd8dd5_47
        value_50 = value_49
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_41, value_42, value_50, "compare", True, True)
        return value_51
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_52
        return None
    except _Return as returned:
        return returned.value
