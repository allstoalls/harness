# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1 = False
def fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1, unit_2e5ff991553d, unit_5f1acd6a945c, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1 = True
    try:
        value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256(state)
            def clone():
                return value_2()
            return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "EventsService", value_1, "EventsService_6451", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l14_1e0578a88a_6 = _Cell(value_6)
        value_8 = local_t2p_l14_1e0578a88a_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99 = False
def fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2, local_t2p_l94_457d2acd90_3, local_t2p_l95_83189293b8_4, local_t2p_l96_15cb31a92e_5, local_t2p_l97_710aa6b62f_6, local_t2p_l98_fb80d8a83a_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99"
    if not _by_value:
        local_t2p_l91_73f9084c56_0 = local_t2p_l91_73f9084c56_0._value if not local_t2p_l91_73f9084c56_0._state else local_t2p_l91_73f9084c56_0.get()
        local_t2p_l92_887e886a3b_1 = local_t2p_l92_887e886a3b_1._value if not local_t2p_l92_887e886a3b_1._state else local_t2p_l92_887e886a3b_1.get()
        local_t2p_l93_bae8f70828_2 = local_t2p_l93_bae8f70828_2._value if not local_t2p_l93_bae8f70828_2._state else local_t2p_l93_bae8f70828_2.get()
        local_t2p_l94_457d2acd90_3 = local_t2p_l94_457d2acd90_3._value if not local_t2p_l94_457d2acd90_3._state else local_t2p_l94_457d2acd90_3.get()
        local_t2p_l95_83189293b8_4 = local_t2p_l95_83189293b8_4._value if not local_t2p_l95_83189293b8_4._state else local_t2p_l95_83189293b8_4.get()
        local_t2p_l96_15cb31a92e_5 = local_t2p_l96_15cb31a92e_5._value if not local_t2p_l96_15cb31a92e_5._state else local_t2p_l96_15cb31a92e_5.get()
        local_t2p_l98_fb80d8a83a_7 = local_t2p_l98_fb80d8a83a_7._value if not local_t2p_l98_fb80d8a83a_7._state else local_t2p_l98_fb80d8a83a_7.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99, unit_51fda80c043a, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99 = True
    try:
        value_9 = local_t2p_l91_73f9084c56_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l92_887e886a3b_1
        value_12 = local_t2p_l93_bae8f70828_2
        value_13 = local_t2p_l94_457d2acd90_3
        value_14 = local_t2p_l98_fb80d8a83a_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l95_83189293b8_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l96_15cb31a92e_5
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l98_fb80d8a83a_7
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_20, 0.0, True)
        value_22 = unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_fn_9052__c4d5076e26(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815 = False
def fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4, local_t2p_l111_90fcc95819_5, local_t2p_l112_d2555c70f0_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815"
    if not _by_value:
        local_t2p_l106_ce297db04e_0 = local_t2p_l106_ce297db04e_0._value if not local_t2p_l106_ce297db04e_0._state else local_t2p_l106_ce297db04e_0.get()
        local_t2p_l107_4e12ac27c8_1 = local_t2p_l107_4e12ac27c8_1._value if not local_t2p_l107_4e12ac27c8_1._state else local_t2p_l107_4e12ac27c8_1.get()
        local_t2p_l108_d9cd7b3475_2 = local_t2p_l108_d9cd7b3475_2._value if not local_t2p_l108_d9cd7b3475_2._state else local_t2p_l108_d9cd7b3475_2.get()
        local_t2p_l109_9cb708f1bd_3 = local_t2p_l109_9cb708f1bd_3._value if not local_t2p_l109_9cb708f1bd_3._state else local_t2p_l109_9cb708f1bd_3.get()
        local_t2p_l110_ea352cdc7a_4 = local_t2p_l110_ea352cdc7a_4._value if not local_t2p_l110_ea352cdc7a_4._state else local_t2p_l110_ea352cdc7a_4.get()
        local_t2p_l112_d2555c70f0_6 = local_t2p_l112_d2555c70f0_6._value if not local_t2p_l112_d2555c70f0_6._state else local_t2p_l112_d2555c70f0_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815, unit_51fda80c043a, unit_f04bce8feb40
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815 = True
    try:
        value_8 = local_t2p_l106_ce297db04e_0
        value_9 = local_t2p_l107_4e12ac27c8_1
        value_10 = local_t2p_l108_d9cd7b3475_2
        value_11 = local_t2p_l112_d2555c70f0_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l109_9cb708f1bd_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l110_ea352cdc7a_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l112_d2555c70f0_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_fn_9044__413d8702fb(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46 = False
def fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46"
    if not _by_value:
        local_t2p_l113_2af19f2002_0 = local_t2p_l113_2af19f2002_0._value if not local_t2p_l113_2af19f2002_0._state else local_t2p_l113_2af19f2002_0.get()
        local_t2p_l114_c1b047f1d0_1 = local_t2p_l114_c1b047f1d0_1._value if not local_t2p_l114_c1b047f1d0_1._state else local_t2p_l114_c1b047f1d0_1.get()
        local_t2p_l115_7d3eede67d_2 = local_t2p_l115_7d3eede67d_2._value if not local_t2p_l115_7d3eede67d_2._state else local_t2p_l115_7d3eede67d_2.get()
        local_t2p_l116_1b5eaeac14_3 = local_t2p_l116_1b5eaeac14_3._value if not local_t2p_l116_1b5eaeac14_3._state else local_t2p_l116_1b5eaeac14_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "thisArg", False, True)
        local_t2p_l117_eddef7ff3e_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hooks", False, True)
        local_t2p_l118_0f6ac37989_7 = value_7
        value_9 = local_t2p_l114_c1b047f1d0_1
        local_t2p_l119_ee62bc8e3f_9 = value_9
        value_11 = local_t2p_l119_ee62bc8e3f_9
        value_12 = "_resolve"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l120_83e9545801_14 = value_14
        value_16 = local_t2p_l119_ee62bc8e3f_9
        value_17 = local_t2p_l120_83e9545801_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l121_e79894b9e9_18 = value_18
        value_20 = local_t2p_l121_e79894b9e9_18
        value_21 = local_t2p_l119_ee62bc8e3f_9
        value_22 = local_t2p_l120_83e9545801_14
        value_23 = local_t2p_l115_7d3eede67d_2
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l116_1b5eaeac14_3
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_24, value_26], 2)
        local_t2p_l122_6062ad4e09_27 = _Cell(value_27)
        value_29 = local_t2p_l122_6062ad4e09_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_30, True)
        value_32 = value_31
        value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_32, True)
        local_t2p_l123_b768544202_33 = value_33
        value_35 = local_t2p_l117_eddef7ff3e_5
        local_t2p_l124_90f030d837_35 = _Cell(None, False)
        value_37 = None
        try:
            try:
                value_39 = local_t2p_l123_b768544202_33
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_39, 0.0, True)
                local_t2p_l124_90f030d837_35._value = value_40
                local_t2p_l124_90f030d837_35._state = 0
            except _Thrown as value_38:
                if value_38.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l125_dfc203f750_40 = _Cell(value_38.value)
                    value_42 = None
                    try:
                        try:
                            def value_44():
                                nonlocal local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3
                                value_45 = None
                                try:
                                    try:
                                        value_47 = local_t2p_l123_b768544202_33
                                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_47, True)
                                    except _Thrown as value_46:
                                        if value_46.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l126_a538c967b7_48 = _Cell(value_46.value)
                                        else:
                                            raise
                                except BaseException as value_46:
                                    value_45 = value_46
                                if not isinstance(value_45, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_45):
                                            pass
                                    except BaseException as value_46:
                                        value_45 = value_46
                                if value_45 is not None:
                                    raise value_45
                            value_44()
                        except _Thrown as value_43:
                            if value_43.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l127_ca7e0756c7_49 = _Cell(value_43.value)
                            else:
                                raise
                    except BaseException as value_43:
                        value_42 = value_43
                    if not isinstance(value_42, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_42):
                                pass
                        except BaseException as value_43:
                            value_42 = value_43
                    if value_42 is not None:
                        raise value_42
                    value_51 = local_t2p_l125_dfc203f750_40._value if not local_t2p_l125_dfc203f750_40._state else local_t2p_l125_dfc203f750_40.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_51, True)
                else:
                    raise
        except BaseException as value_38:
            value_37 = value_38
        if not isinstance(value_37, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_37):
                    pass
            except BaseException as value_38:
                value_37 = value_38
        if value_37 is not None:
            raise value_37
        value_52 = local_t2p_l124_90f030d837_35._value if not local_t2p_l124_90f030d837_35._state else local_t2p_l124_90f030d837_35.get()
        value_53 = value_52
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_53, True)
        value_55 = local_t2p_l118_0f6ac37989_7
        local_t2p_l128_3a025aedb1_55 = _Cell(None, False)
        value_57 = None
        try:
            try:
                value_59 = local_t2p_l123_b768544202_33
                value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_59, 1.0, True)
                local_t2p_l128_3a025aedb1_55._value = value_60
                local_t2p_l128_3a025aedb1_55._state = 0
            except _Thrown as value_58:
                if value_58.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l129_56603719a4_60 = _Cell(value_58.value)
                    value_62 = None
                    try:
                        try:
                            def value_64():
                                nonlocal local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3
                                value_65 = None
                                try:
                                    try:
                                        value_67 = local_t2p_l123_b768544202_33
                                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_67, True)
                                    except _Thrown as value_66:
                                        if value_66.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l130_57da4bd172_68 = _Cell(value_66.value)
                                        else:
                                            raise
                                except BaseException as value_66:
                                    value_65 = value_66
                                if not isinstance(value_65, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_65):
                                            pass
                                    except BaseException as value_66:
                                        value_65 = value_66
                                if value_65 is not None:
                                    raise value_65
                            value_64()
                        except _Thrown as value_63:
                            if value_63.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l131_8161343142_69 = _Cell(value_63.value)
                            else:
                                raise
                    except BaseException as value_63:
                        value_62 = value_63
                    if not isinstance(value_62, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_62):
                                pass
                        except BaseException as value_63:
                            value_62 = value_63
                    if value_62 is not None:
                        raise value_62
                    value_71 = local_t2p_l129_56603719a4_60._value if not local_t2p_l129_56603719a4_60._state else local_t2p_l129_56603719a4_60.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_71, True)
                else:
                    raise
        except BaseException as value_58:
            value_57 = value_58
        if not isinstance(value_57, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_57):
                    pass
            except BaseException as value_58:
                value_57 = value_58
        if value_57 is not None:
            raise value_57
        value_72 = local_t2p_l128_3a025aedb1_55._value if not local_t2p_l128_3a025aedb1_55._state else local_t2p_l128_3a025aedb1_55.get()
        value_73 = value_72
        value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_73, True)
        value_75 = local_t2p_l123_b768544202_33
        value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_75, 2.0, True)
        value_77 = local_t2p_l118_0f6ac37989_7
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        local_t2p_l132_5f21fb8a24_78 = value_78
        value_80 = local_t2p_l132_5f21fb8a24_78
        value_81 = "map"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
        local_t2p_l133_93c8fd8dd5_83 = value_83
        value_85 = local_t2p_l132_5f21fb8a24_78
        value_86 = local_t2p_l133_93c8fd8dd5_83
        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
        local_t2p_l134_a802cd0be7_87 = value_87
        value_89 = local_t2p_l134_a802cd0be7_87
        value_90 = local_t2p_l132_5f21fb8a24_78
        value_91 = local_t2p_l133_93c8fd8dd5_83
        value_92 = local_t2p_l113_2af19f2002_0
        value_93 = _Cell(value_92)
        value_94 = local_t2p_l115_7d3eede67d_2
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l117_eddef7ff3e_5
        value_97 = _Cell(value_96)
        def value_98(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_99 = capture0._value if not capture0._state else capture0.get()
                value_100 = _Cell(value_99)
                value_101 = capture1._value if not capture1._state else capture1.get()
                value_102 = _storage._copy_e18b50ad06c684(value_101, True)
                value_103 = _Cell(value_102)
                value_104 = capture2._value if not capture2._state else capture2.get()
                value_105 = _Cell(value_104)
                return value_98(value_100, value_103, value_105)
            return _Function(fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815), (state, capture0, capture1, capture2,))
        value_106 = value_98(value_93, value_95, value_97)
        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_106, True)
        value_108 = _Cell(value_107)
        value_109 = _Vector([value_108], 1)
        local_t2p_l135_096085a258_109 = _Cell(value_109)
        value_111 = local_t2p_l135_096085a258_109
        value_112 = value_111
        value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_112, True)
        value_114 = value_113
        raise _Return(value_114)
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_115)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73(state, local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73"
    if not _by_value:
        local_t2p_l243_ca8ea9adc4_0 = local_t2p_l243_ca8ea9adc4_0._value if not local_t2p_l243_ca8ea9adc4_0._state else local_t2p_l243_ca8ea9adc4_0.get()
        local_t2p_l244_a1c0e986e2_1 = local_t2p_l244_a1c0e986e2_1._value if not local_t2p_l244_a1c0e986e2_1._state else local_t2p_l244_a1c0e986e2_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73, unit_0dd3dce74113, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73 = True
    try:
        value_3 = local_t2p_l244_a1c0e986e2_1
        value_4 = local_t2p_l244_a1c0e986e2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:9513:9535:arrayPattern", True)
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_5, 1.0, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l244_a1c0e986e2_1
        value_9 = local_t2p_l243_ca8ea9adc4_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b(state, local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b"
    if not _by_value:
        local_t2p_l252_8ef0626be3_1 = local_t2p_l252_8ef0626be3_1._value if not local_t2p_l252_8ef0626be3_1._state else local_t2p_l252_8ef0626be3_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b = True
    try:
        value_3 = local_t2p_l252_8ef0626be3_1
        value_4 = local_t2p_l252_8ef0626be3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:9513:9535:arrayPattern", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_3, value_5, True)
        value_7 = local_t2p_l252_8ef0626be3_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429(state, local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, local_t2p_l739_4aee615c49_2, local_t2p_l740_230f100a43_3, local_t2p_l741_e8080ec6eb_4, local_t2p_l742_10aee942ea_5, local_t2p_l743_aba8945b7f_6, local_t2p_l744_2ee26dfba0_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429"
    if not _by_value:
        local_t2p_l737_ae3796d40f_0 = local_t2p_l737_ae3796d40f_0._value if not local_t2p_l737_ae3796d40f_0._state else local_t2p_l737_ae3796d40f_0.get()
        local_t2p_l741_e8080ec6eb_4 = local_t2p_l741_e8080ec6eb_4._value if not local_t2p_l741_e8080ec6eb_4._state else local_t2p_l741_e8080ec6eb_4.get()
        local_t2p_l742_10aee942ea_5 = local_t2p_l742_10aee942ea_5._value if not local_t2p_l742_10aee942ea_5._state else local_t2p_l742_10aee942ea_5.get()
        local_t2p_l743_aba8945b7f_6 = local_t2p_l743_aba8945b7f_6._value if not local_t2p_l743_aba8945b7f_6._state else local_t2p_l743_aba8945b7f_6.get()
        local_t2p_l744_2ee26dfba0_7 = local_t2p_l744_2ee26dfba0_7._value if not local_t2p_l744_2ee26dfba0_7._state else local_t2p_l744_2ee26dfba0_7.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f04bce8feb40, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429 = True
    try:
        value_9 = local_t2p_l742_10aee942ea_5
        value_10 = "internal/update"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l745_f8b0d923a9_14 = value_14
        value_16 = local_t2p_l745_f8b0d923a9_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l744_2ee26dfba0_7
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "global", True)
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
            value_22 = not (value_21)
            value_23 = value_22
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
            value_18 = value_24
        else:
            value_25 = local_t2p_l745_f8b0d923a9_14
            value_18 = value_25
        value_26 = value_18
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hooks", False, True)
            local_t2p_l746_59fb67cb5d_28 = value_28
            value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "method", False, True)
            local_t2p_l747_6887dac200_30 = value_30
            value_32 = local_t2p_l746_59fb67cb5d_28
            value_33 = local_t2p_l741_e8080ec6eb_4
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "fiber", True)
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "_hooks", True)
            local_t2p_l748_c69dc87999_35 = value_35
            value_37 = "internal/update"
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
            local_t2p_l749_43b5bcfde9_38 = value_38
            value_40 = local_t2p_l748_c69dc87999_35
            value_41 = local_t2p_l749_43b5bcfde9_38
            value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_40, value_41, True)
            local_t2p_l750_a99328a5cb_42 = value_42
            value_44 = local_t2p_l750_a99328a5cb_42
            value_45 = value_44.tag
            value_46 = value_45 == 0
            value_47 = value_46
            if not value_46:
                value_48 = local_t2p_l750_a99328a5cb_42
                value_49 = value_48.tag
                value_50 = value_49 == 1
                value_47 = value_50
            if value_47:
                value_52 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                value_52 = value_52._value if not value_52._state else value_52.get()
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_52, "DisposableList", "DisposableList", True)
                value_54 = _Vector([], 0)
                local_t2p_l751_0ff01b33b6_54 = _Cell(value_54)
                value_56 = local_t2p_l751_0ff01b33b6_54
                value_57 = value_56
                value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_53, value_57, True)
                local_t2p_l752_f592c34038_58 = value_58
                value_60 = local_t2p_l748_c69dc87999_35
                value_61 = local_t2p_l749_43b5bcfde9_38
                value_62 = local_t2p_l752_f592c34038_58
                value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_60, value_61, value_62, True, True)
                value_64 = local_t2p_l752_f592c34038_58
                value_65 = value_64
                value_51 = value_65
            else:
                value_66 = local_t2p_l750_a99328a5cb_42
                value_51 = value_66
            value_67 = value_51
            value_68 = value_67
            value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_68, True)
            value_70 = local_t2p_l747_6887dac200_30
            value_71 = local_t2p_l744_2ee26dfba0_7
            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "prepend", True)
            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
            if value_73:
                value_75 = "unshift"
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                value_74 = value_76
            else:
                value_77 = "push"
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                value_74 = value_78
            value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_74, True)
            value_80 = local_t2p_l741_e8080ec6eb_4
            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "fiber", True)
            local_t2p_l753_373fe7cb50_81 = value_81
            value_83 = local_t2p_l753_373fe7cb50_81
            value_84 = "effect"
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
            value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
            local_t2p_l754_13cbea76dc_86 = value_86
            value_88 = local_t2p_l753_373fe7cb50_81
            value_89 = local_t2p_l754_13cbea76dc_86
            value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
            local_t2p_l755_ee96717f92_90 = value_90
            value_92 = local_t2p_l755_ee96717f92_90
            value_93 = local_t2p_l753_373fe7cb50_81
            value_94 = local_t2p_l754_13cbea76dc_86
            value_95 = local_t2p_l737_ae3796d40f_0
            value_96 = _Cell(value_95)
            value_97 = local_t2p_l743_aba8945b7f_6
            value_98 = _Cell(value_97)
            value_99 = local_t2p_l746_59fb67cb5d_28
            value_100 = _Cell(value_99)
            value_101 = local_t2p_l747_6887dac200_30
            value_102 = _Cell(value_101)
            def value_103(capture0, capture1, capture2, capture3):
                def invoke(argument4, argument5, argument6, argument7):
                    return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                def clone():
                    value_104 = capture0._value if not capture0._state else capture0.get()
                    value_105 = _Cell(value_104)
                    value_106 = capture1._value if not capture1._state else capture1.get()
                    value_107 = _storage._copy_e18b50ad06c684(value_106, True)
                    value_108 = _Cell(value_107)
                    value_109 = capture2._value if not capture2._state else capture2.get()
                    value_110 = _Cell(value_109)
                    value_111 = capture3._value if not capture3._state else capture3.get()
                    value_112 = _Cell(value_111)
                    return value_103(value_105, value_108, value_110, value_112)
                return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de), (state, capture0, capture1, capture2, capture3,))
            value_113 = value_103(value_96, value_98, value_100, value_102)
            value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_113, True)
            value_115 = _Cell(value_114)
            value_116 = "ctx.on(\"internal/update\")"
            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
            value_118 = _Cell(value_117)
            value_119 = _Vector([value_115, value_118], 2)
            local_t2p_l756_af3588b420_119 = _Cell(value_119)
            value_121 = local_t2p_l756_af3588b420_119
            value_122 = value_121
            value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_122, True)
            value_124 = value_123
            return value_124
        else:
            pass
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_125
        return None
    except _Return as returned:
        return returned.value
