# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_as_2cc82997c4 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_2cc82997c4(state, local_t2p_l230_8e22a7c75d_0, local_t2p_l231_a364d5672e_1, local_t2p_l232_30d45adcf1_2, local_t2p_l233_e0ea624ee3_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_2cc82997c4"
    if not _by_value:
        local_t2p_l230_8e22a7c75d_0 = local_t2p_l230_8e22a7c75d_0._value if not local_t2p_l230_8e22a7c75d_0._state else local_t2p_l230_8e22a7c75d_0.get()
        local_t2p_l231_a364d5672e_1 = local_t2p_l231_a364d5672e_1._value if not local_t2p_l231_a364d5672e_1._state else local_t2p_l231_a364d5672e_1.get()
        local_t2p_l232_30d45adcf1_2 = local_t2p_l232_30d45adcf1_2._value if not local_t2p_l232_30d45adcf1_2._state else local_t2p_l232_30d45adcf1_2.get()
        local_t2p_l233_e0ea624ee3_3 = local_t2p_l233_e0ea624ee3_3._value if not local_t2p_l233_e0ea624ee3_3._state else local_t2p_l233_e0ea624ee3_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_2cc82997c4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_55be0e491afa, unit_7b3fe7ddb961, unit_a08a743a62ea, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_2cc82997c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_2 as unit_55be0e491afa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_2cc82997c4 = True
    try:
        value_5 = local_t2p_l233_e0ea624ee3_3
        value_6 = local_t2p_l233_e0ea624ee3_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6, True)
        local_t2p_l234_99f8724dff_7 = value_7
        value_9 = local_t2p_l234_99f8724dff_7
        value_10 = "create"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l235_26c22d455c_12 = value_12
        value_14 = local_t2p_l234_99f8724dff_7
        value_15 = local_t2p_l235_26c22d455c_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l236_fe30b3e5b5_16 = value_16
        value_18 = local_t2p_l236_fe30b3e5b5_16
        value_19 = local_t2p_l234_99f8724dff_7
        value_20 = local_t2p_l235_26c22d455c_12
        value_21 = local_t2p_l231_a364d5672e_1
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = local_t2p_l233_e0ea624ee3_3
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, "id_3659", True)
        value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_22, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l237_c486ecb3d7_27 = _Cell(value_27)
        value_29 = local_t2p_l237_c486ecb3d7_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_30, True)
        value_32 = value_31
        local_t2p_l238_82cc8a8f4f_32 = value_32
        value_34 = local_t2p_l238_82cc8a8f4f_32
        value_35 = "catch"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
        local_t2p_l239_4a1fc9c484_37 = value_37
        value_39 = local_t2p_l238_82cc8a8f4f_32
        value_40 = local_t2p_l239_4a1fc9c484_37
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
        local_t2p_l240_b2de68daa3_41 = value_41
        value_43 = local_t2p_l240_b2de68daa3_41
        value_44 = local_t2p_l238_82cc8a8f4f_32
        value_45 = local_t2p_l239_4a1fc9c484_37
        value_46 = local_t2p_l232_30d45adcf1_2
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l233_e0ea624ee3_3
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_48, True)
        value_50 = _Cell(value_49)
        def value_51(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _Cell(value_52)
                value_54 = capture1._value if not capture1._state else capture1.get()
                value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                value_56 = _Cell(value_55)
                return value_51(value_53, value_56)
            return _Function(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f, invoke, clone, state._function_code(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f), (state, capture0, capture1,))
        value_57 = value_51(value_47, value_50)
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_57, True)
        value_59 = _Cell(value_58)
        value_60 = _Vector([value_59], 1)
        local_t2p_l241_ea025e53d8_60 = _Cell(value_60)
        value_62 = local_t2p_l241_ea025e53d8_60
        value_63 = value_62
        value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_63, True)
        value_65 = value_64
        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_65, True)
        value_67 = local_t2p_l233_e0ea624ee3_3
        value_68 = local_t2p_l230_8e22a7c75d_0
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l231_a364d5672e_1
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l232_30d45adcf1_2
        value_73 = _Cell(value_72)
        def value_74(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_53b8cb10e8(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_75 = capture0._value if not capture0._state else capture0.get()
                value_76 = _storage._copy_e18b50ad06c684(value_75, True)
                value_77 = _Cell(value_76)
                value_78 = capture1._value if not capture1._state else capture1.get()
                value_79 = _Cell(value_78)
                value_80 = capture2._value if not capture2._state else capture2.get()
                value_81 = _Cell(value_80)
                return value_74(value_77, value_79, value_81)
            return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_53b8cb10e8, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_53b8cb10e8), (state, capture0, capture1, capture2,))
        value_82 = value_74(value_69, value_71, value_73)
        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_67, value_82, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_fc483cef45 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_fc483cef45(state, local_t2p_l295_2000fa4f39_0, local_t2p_l296_e9b6d1fa5b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_fc483cef45"
    if not _by_value:
        local_t2p_l295_2000fa4f39_0 = local_t2p_l295_2000fa4f39_0._value if not local_t2p_l295_2000fa4f39_0._state else local_t2p_l295_2000fa4f39_0.get()
        local_t2p_l296_e9b6d1fa5b_1 = local_t2p_l296_e9b6d1fa5b_1._value if not local_t2p_l296_e9b6d1fa5b_1._state else local_t2p_l296_e9b6d1fa5b_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_fc483cef45, unit_8667e5abd78d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_fc483cef45:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_4 as unit_8667e5abd78d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_fc483cef45 = True
    try:
        value_3 = local_t2p_l296_e9b6d1fa5b_1
        value_4 = local_t2p_l296_e9b6d1fa5b_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "ids_3562", value_5, True)
        value_7 = local_t2p_l296_e9b6d1fa5b_1
        value_8 = local_t2p_l295_2000fa4f39_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_37d3a386a9(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_37d3a386a9, invoke, clone, state._function_code(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_37d3a386a9), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_435158b54f = False
def fn_vendor_loader_src_config_group_ts_t2p_as_435158b54f(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_435158b54f"
    if not _by_value:
        local_t2p_l320_011cf9de93_0 = local_t2p_l320_011cf9de93_0._value if not local_t2p_l320_011cf9de93_0._state else local_t2p_l320_011cf9de93_0.get()
        local_t2p_l321_fbd27d887b_1 = local_t2p_l321_fbd27d887b_1._value if not local_t2p_l321_fbd27d887b_1._state else local_t2p_l321_fbd27d887b_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_435158b54f, unit_201ee838ff6f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_cb71145493b5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_435158b54f:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_3 as unit_cb71145493b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_435158b54f = True
    try:
        value_3 = local_t2p_l321_fbd27d887b_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l322_de35ee4485_4 = value_4
        value_6 = local_t2p_l322_de35ee4485_4
        value_7 = "fromEntries"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l323_ed570822ba_9 = value_9
        value_11 = local_t2p_l322_de35ee4485_4
        value_12 = local_t2p_l323_ed570822ba_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l324_b4cf9a5979_13 = value_13
        value_15 = local_t2p_l324_b4cf9a5979_13
        value_16 = local_t2p_l322_de35ee4485_4
        value_17 = local_t2p_l323_ed570822ba_9
        value_18 = local_t2p_l321_fbd27d887b_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "config_3184", True)
        local_t2p_l325_70cef00322_19 = value_19
        value_21 = local_t2p_l325_70cef00322_19
        value_22 = "map"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l326_c078a6d1d4_24 = value_24
        value_26 = local_t2p_l325_70cef00322_19
        value_27 = local_t2p_l326_c078a6d1d4_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l327_e6eb69a503_28 = value_28
        value_30 = local_t2p_l327_e6eb69a503_28
        value_31 = local_t2p_l325_70cef00322_19
        value_32 = local_t2p_l326_c078a6d1d4_24
        value_33 = local_t2p_l320_011cf9de93_0
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_ca_35e5f46630(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_ca_35e5f46630, invoke, clone, state._function_code(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_ca_35e5f46630), (state, capture0,))
        value_38 = value_35(value_34)
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_38, True)
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l328_670452ffce_41 = _Cell(value_41)
        value_43 = local_t2p_l328_670452ffce_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_44, True)
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_47], 1)
        local_t2p_l329_66e44cccec_48 = _Cell(value_48)
        value_50 = local_t2p_l329_66e44cccec_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_51, True)
        value_53 = value_52
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_53, True)
        value_55 = local_t2p_l321_fbd27d887b_1
        value_56 = local_t2p_l320_011cf9de93_0
        value_57 = _Cell(value_56)
        def value_58(capture0):
            def invoke(argument1):
                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_as_be7c7480f0(state, capture0, _Cell(argument1))
            def clone():
                value_59 = capture0._value if not capture0._state else capture0.get()
                value_60 = _Cell(value_59)
                return value_58(value_60)
            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_as_be7c7480f0, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_as_be7c7480f0), (state, capture0,))
        value_61 = value_58(value_57)
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_55, value_61, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_fn_c5b36ee84c = False
def fn_vendor_loader_src_config_group_ts_t2p_fn_c5b36ee84c(state, local_t2p_l332_2e8e5cea2c_0, local_t2p_l333_c4a0bbdee7_1, local_t2p_l334_b526001ead_2, local_t2p_l335_a902c26e78_3, local_t2p_l336_38fbb941ca_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_fn_c5b36ee84c"
    if not _by_value:
        local_t2p_l336_38fbb941ca_4 = local_t2p_l336_38fbb941ca_4._value if not local_t2p_l336_38fbb941ca_4._state else local_t2p_l336_38fbb941ca_4.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_c5b36ee84c, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_c5b36ee84c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_c5b36ee84c = True
    try:
        value_6 = local_t2p_l336_38fbb941ca_4
        local_t2p_l337_e2a8cb9c5b_6 = value_6
        value_8 = local_t2p_l337_e2a8cb9c5b_6
        value_9 = value_8.tag
        value_10 = value_9 == 0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l337_e2a8cb9c5b_6
            value_13 = value_12.tag
            value_14 = value_13 == 1
            value_11 = value_14
        if value_11:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = value_16
        else:
            value_17 = local_t2p_l337_e2a8cb9c5b_6
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "id", True)
            value_15 = value_18
        value_19 = value_15
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l336_38fbb941ca_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_20, value_22], 2)
        local_t2p_l338_73e917c1d2_23 = _Cell(value_23)
        value_25 = local_t2p_l338_73e917c1d2_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_26, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value
