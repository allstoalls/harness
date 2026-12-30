# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_async_96_7ec1252322 = False
def fn_vendor_cordis_src_events_ts_t2p_async_96_7ec1252322(state, local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1, local_t2p_l186_9ff616a9ae_2, local_t2p_l187_a8ac76b31e_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_96_7ec1252322"
    if not _by_value:
        local_t2p_l187_a8ac76b31e_3 = local_t2p_l187_a8ac76b31e_3._value if not local_t2p_l187_a8ac76b31e_3._state else local_t2p_l187_a8ac76b31e_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_7ec1252322, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_7ec1252322:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_7ec1252322 = True
    try:
        value_5 = local_t2p_l187_a8ac76b31e_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_10635_48ad948644 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_10635_48ad948644(state, local_t2p_l272_de3e04135b_0, local_t2p_l273_599ca134c8_1, local_t2p_l274_814c01004e_2, local_t2p_l275_13f950b6f8_3, local_t2p_l276_55f02fefb6_4, local_t2p_l277_0aa4415d08_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_10635_48ad948644"
    if not _by_value:
        local_t2p_l273_599ca134c8_1 = local_t2p_l273_599ca134c8_1._value if not local_t2p_l273_599ca134c8_1._state else local_t2p_l273_599ca134c8_1.get()
        local_t2p_l277_0aa4415d08_5 = local_t2p_l277_0aa4415d08_5._value if not local_t2p_l277_0aa4415d08_5._state else local_t2p_l277_0aa4415d08_5.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_10635_48ad948644, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_10635_48ad948644:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_10635_48ad948644 = True
    try:
        value_7 = local_t2p_l273_599ca134c8_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "logger", True)
        local_t2p_l278_ed361bf816_9 = value_9
        value_11 = local_t2p_l278_ed361bf816_9
        value_12 = "error"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l279_6d31a1df08_14 = value_14
        value_16 = local_t2p_l278_ed361bf816_9
        value_17 = local_t2p_l279_6d31a1df08_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l280_ccb2842d97_18 = value_18
        value_20 = local_t2p_l280_ccb2842d97_18
        value_21 = local_t2p_l278_ed361bf816_9
        value_22 = local_t2p_l279_6d31a1df08_14
        value_23 = local_t2p_l277_0aa4415d08_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l281_864fd093f5_25 = _Cell(value_25)
        value_27 = local_t2p_l281_864fd093f5_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_debf06bf7e = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_debf06bf7e(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_debf06bf7e"
    if not _by_value:
        local_t2p_l406_d8306e591d_0 = local_t2p_l406_d8306e591d_0._value if not local_t2p_l406_d8306e591d_0._state else local_t2p_l406_d8306e591d_0.get()
        local_t2p_l407_abe4c55afc_1 = local_t2p_l407_abe4c55afc_1._value if not local_t2p_l407_abe4c55afc_1._state else local_t2p_l407_abe4c55afc_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_debf06bf7e, unit_340e9d87ecfb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_debf06bf7e:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_a as unit_340e9d87ecfb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_debf06bf7e = True
    try:
        value_3 = local_t2p_l407_abe4c55afc_1
        value_4 = local_t2p_l407_abe4c55afc_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:11029:11043:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l407_abe4c55afc_1
        value_8 = local_t2p_l406_d8306e591d_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_ba4f6253bc(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_ba4f6253bc, invoke, clone, state._function_code(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_ba4f6253bc), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e985081f1d = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_e985081f1d(state, local_t2p_l496_5b2a6fdfe1_0, local_t2p_l497_ae6655a79d_1, local_t2p_l498_469f77a78e_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_e985081f1d"
    if not _by_value:
        local_t2p_l496_5b2a6fdfe1_0 = local_t2p_l496_5b2a6fdfe1_0._value if not local_t2p_l496_5b2a6fdfe1_0._state else local_t2p_l496_5b2a6fdfe1_0.get()
        local_t2p_l497_ae6655a79d_1 = local_t2p_l497_ae6655a79d_1._value if not local_t2p_l497_ae6655a79d_1._state else local_t2p_l497_ae6655a79d_1.get()
        local_t2p_l498_469f77a78e_2 = local_t2p_l498_469f77a78e_2._value if not local_t2p_l498_469f77a78e_2._state else local_t2p_l498_469f77a78e_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e985081f1d, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_98b689c1db8d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e985081f1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e985081f1d = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "thisArg", False, True)
        local_t2p_l499_e1383f4d52_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hooks", False, True)
        local_t2p_l500_93817ce5d7_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inner", False, True)
        local_t2p_l501_1fb8749e80_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "index", True, True)
        local_t2p_l502_99e128b1e4_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dispatch", False, True)
        local_t2p_l503_ed16e6bea3_12 = value_12
        value_14 = local_t2p_l497_ae6655a79d_1
        local_t2p_l504_6040cb87d3_14 = value_14
        value_16 = local_t2p_l504_6040cb87d3_14
        value_17 = "_resolve"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
        local_t2p_l505_c54c4e8bce_19 = value_19
        value_21 = local_t2p_l504_6040cb87d3_14
        value_22 = local_t2p_l505_c54c4e8bce_19
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
        local_t2p_l506_edb8dfdf9f_23 = value_23
        value_25 = local_t2p_l506_edb8dfdf9f_23
        value_26 = local_t2p_l504_6040cb87d3_14
        value_27 = local_t2p_l505_c54c4e8bce_19
        value_28 = "waterfall"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l498_469f77a78e_2
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_30, value_32], 2)
        local_t2p_l507_974132fc1e_33 = _Cell(value_33)
        value_35 = local_t2p_l507_974132fc1e_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_36, True)
        value_38 = value_37
        value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_38, True)
        local_t2p_l508_c00033ee7a_39 = value_39
        value_41 = local_t2p_l499_e1383f4d52_4
        local_t2p_l509_30ff9f5cf5_41 = _Cell(None, False)
        value_43 = None
        try:
            try:
                value_45 = local_t2p_l508_c00033ee7a_39
                value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_45, 0.0, True)
                local_t2p_l509_30ff9f5cf5_41._value = value_46
                local_t2p_l509_30ff9f5cf5_41._state = 0
            except _Thrown as value_44:
                if value_44.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l510_f728cb540b_46 = _Cell(value_44.value)
                    value_48 = None
                    try:
                        try:
                            def value_50():
                                nonlocal local_t2p_l496_5b2a6fdfe1_0, local_t2p_l497_ae6655a79d_1, local_t2p_l498_469f77a78e_2
                                value_51 = None
                                try:
                                    try:
                                        value_53 = local_t2p_l508_c00033ee7a_39
                                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_53, True)
                                    except _Thrown as value_52:
                                        if value_52.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l511_fda375da5f_54 = _Cell(value_52.value)
                                        else:
                                            raise
                                except BaseException as value_52:
                                    value_51 = value_52
                                if not isinstance(value_51, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_51):
                                            pass
                                    except BaseException as value_52:
                                        value_51 = value_52
                                if value_51 is not None:
                                    raise value_51
                            value_50()
                        except _Thrown as value_49:
                            if value_49.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l512_06d1e42187_55 = _Cell(value_49.value)
                            else:
                                raise
                    except BaseException as value_49:
                        value_48 = value_49
                    if not isinstance(value_48, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_48):
                                pass
                        except BaseException as value_49:
                            value_48 = value_49
                    if value_48 is not None:
                        raise value_48
                    value_57 = local_t2p_l510_f728cb540b_46._value if not local_t2p_l510_f728cb540b_46._state else local_t2p_l510_f728cb540b_46.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_57, True)
                else:
                    raise
        except BaseException as value_44:
            value_43 = value_44
        if not isinstance(value_43, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_43):
                    pass
            except BaseException as value_44:
                value_43 = value_44
        if value_43 is not None:
            raise value_43
        value_58 = local_t2p_l509_30ff9f5cf5_41._value if not local_t2p_l509_30ff9f5cf5_41._state else local_t2p_l509_30ff9f5cf5_41.get()
        value_59 = value_58
        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_59, True)
        value_61 = local_t2p_l500_93817ce5d7_6
        local_t2p_l513_e75f8ec5d5_61 = _Cell(None, False)
        value_63 = None
        try:
            try:
                value_65 = local_t2p_l508_c00033ee7a_39
                value_66 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_65, 1.0, True)
                local_t2p_l513_e75f8ec5d5_61._value = value_66
                local_t2p_l513_e75f8ec5d5_61._state = 0
            except _Thrown as value_64:
                if value_64.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l514_a1b60fd3d9_66 = _Cell(value_64.value)
                    value_68 = None
                    try:
                        try:
                            def value_70():
                                nonlocal local_t2p_l496_5b2a6fdfe1_0, local_t2p_l497_ae6655a79d_1, local_t2p_l498_469f77a78e_2
                                value_71 = None
                                try:
                                    try:
                                        value_73 = local_t2p_l508_c00033ee7a_39
                                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_73, True)
                                    except _Thrown as value_72:
                                        if value_72.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l515_5a7553e71f_74 = _Cell(value_72.value)
                                        else:
                                            raise
                                except BaseException as value_72:
                                    value_71 = value_72
                                if not isinstance(value_71, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_71):
                                            pass
                                    except BaseException as value_72:
                                        value_71 = value_72
                                if value_71 is not None:
                                    raise value_71
                            value_70()
                        except _Thrown as value_69:
                            if value_69.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l516_ae30b01bc5_75 = _Cell(value_69.value)
                            else:
                                raise
                    except BaseException as value_69:
                        value_68 = value_69
                    if not isinstance(value_68, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_68):
                                pass
                        except BaseException as value_69:
                            value_68 = value_69
                    if value_68 is not None:
                        raise value_68
                    value_77 = local_t2p_l514_a1b60fd3d9_66._value if not local_t2p_l514_a1b60fd3d9_66._state else local_t2p_l514_a1b60fd3d9_66.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_77, True)
                else:
                    raise
        except BaseException as value_64:
            value_63 = value_64
        if not isinstance(value_63, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_63):
                    pass
            except BaseException as value_64:
                value_63 = value_64
        if value_63 is not None:
            raise value_63
        value_78 = local_t2p_l513_e75f8ec5d5_61._value if not local_t2p_l513_e75f8ec5d5_61._state else local_t2p_l513_e75f8ec5d5_61.get()
        value_79 = value_78
        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_79, True)
        value_81 = local_t2p_l508_c00033ee7a_39
        value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_81, 2.0, True)
        value_83 = local_t2p_l501_1fb8749e80_8
        value_84 = local_t2p_l498_469f77a78e_2
        local_t2p_l517_0d317d136f_84 = value_84
        value_86 = local_t2p_l517_0d317d136f_84
        value_87 = "pop"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_86, value_88, True)
        local_t2p_l518_0660c091ee_89 = value_89
        value_91 = local_t2p_l517_0d317d136f_84
        value_92 = local_t2p_l518_0660c091ee_89
        value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_91, value_92, True)
        local_t2p_l519_8cffd8b1b1_93 = value_93
        value_95 = local_t2p_l519_8cffd8b1b1_93
        value_96 = local_t2p_l517_0d317d136f_84
        value_97 = local_t2p_l518_0660c091ee_89
        value_98 = _Vector([], 0)
        local_t2p_l520_24a0ed1c81_98 = _Cell(value_98)
        value_100 = local_t2p_l520_24a0ed1c81_98
        value_101 = value_100
        value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_95, value_96, value_97, value_101, True)
        value_103 = value_102
        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_83, value_103, True)
        value_105 = local_t2p_l502_99e128b1e4_10
        value_106 = 0.0
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_106,))
        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_105, value_107, True)
        value_109 = local_t2p_l503_ed16e6bea3_12
        value_110 = local_t2p_l496_5b2a6fdfe1_0
        value_111 = _Cell(value_110)
        value_112 = local_t2p_l498_469f77a78e_2
        value_113 = _Cell(value_112)
        value_114 = local_t2p_l499_e1383f4d52_4
        value_115 = _Cell(value_114)
        value_116 = local_t2p_l500_93817ce5d7_6
        value_117 = _Cell(value_116)
        value_118 = local_t2p_l501_1fb8749e80_8
        value_119 = _Cell(value_118)
        value_120 = local_t2p_l502_99e128b1e4_10
        value_121 = _Cell(value_120)
        value_122 = local_t2p_l503_ed16e6bea3_12
        value_123 = _Cell(value_122)
        def value_124(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7, argument8, argument9, argument10):
                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
            def clone():
                value_125 = capture0._value if not capture0._state else capture0.get()
                value_126 = _Cell(value_125)
                value_127 = capture1._value if not capture1._state else capture1.get()
                value_128 = _storage._copy_e18b50ad06c684(value_127, True)
                value_129 = _Cell(value_128)
                value_130 = capture2._value if not capture2._state else capture2.get()
                value_131 = _Cell(value_130)
                value_132 = capture3._value if not capture3._state else capture3.get()
                value_133 = _Cell(value_132)
                value_134 = capture4._value if not capture4._state else capture4.get()
                value_135 = _Cell(value_134)
                value_136 = capture5._value if not capture5._state else capture5.get()
                value_137 = _Cell(value_136)
                value_138 = capture6._value if not capture6._state else capture6.get()
                value_139 = _Cell(value_138)
                return value_124(value_126, value_129, value_131, value_133, value_135, value_137, value_139)
            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_140 = value_124(value_111, value_113, value_115, value_117, value_119, value_121, value_123)
        value_141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "dispatch", 0.0, "", False, True, value_140, True)
        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_141, True)
        value_143 = local_t2p_l503_ed16e6bea3_12
        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_146 = _Vector([], 0)
        local_t2p_l521_fb7dbd9e24_146 = _Cell(value_146)
        value_148 = local_t2p_l521_fb7dbd9e24_146
        value_149 = value_148
        value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_144, value_145, value_149, "dispatch", True, True)
        raise _Return(value_150)
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_151)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_139_cfe231a92e = False
def fn_vendor_cordis_src_events_ts_t2p_call_139_cfe231a92e(state, local_t2p_l644_1fb6468999_0, local_t2p_l645_e74e9d1d11_1, local_t2p_l646_9f9576e58c_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_139_cfe231a92e"
    if not _by_value:
        local_t2p_l644_1fb6468999_0 = local_t2p_l644_1fb6468999_0._value if not local_t2p_l644_1fb6468999_0._state else local_t2p_l644_1fb6468999_0.get()
        local_t2p_l645_e74e9d1d11_1 = local_t2p_l645_e74e9d1d11_1._value if not local_t2p_l645_e74e9d1d11_1._state else local_t2p_l645_e74e9d1d11_1.get()
        local_t2p_l646_9f9576e58c_2 = local_t2p_l646_9f9576e58c_2._value if not local_t2p_l646_9f9576e58c_2._state else local_t2p_l646_9f9576e58c_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_139_cfe231a92e, unit_51fda80c043a, unit_97e3fc1394c8
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_139_cfe231a92e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_139_cfe231a92e = True
    try:
        value_4 = local_t2p_l644_1fb6468999_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l645_e74e9d1d11_1
        value_7 = local_t2p_l646_9f9576e58c_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l646_9f9576e58c_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l646_9f9576e58c_2
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 2.0, True)
        value_14 = unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_method_1_f23662c59f(state, value_5, value_6, value_8, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_6996__6697686ef7 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_6996__6697686ef7(state, local_t2p_l716_627dc18c6e_0, local_t2p_l717_52e2ccf3b4_1, local_t2p_l718_7619bdef54_2, local_t2p_l719_923b901014_3, local_t2p_l720_5eb1284116_4, local_t2p_l721_7cc20d5e03_5, local_t2p_l722_eadf510c11_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_6996__6697686ef7"
    if not _by_value:
        local_t2p_l716_627dc18c6e_0 = local_t2p_l716_627dc18c6e_0._value if not local_t2p_l716_627dc18c6e_0._state else local_t2p_l716_627dc18c6e_0.get()
        local_t2p_l717_52e2ccf3b4_1 = local_t2p_l717_52e2ccf3b4_1._value if not local_t2p_l717_52e2ccf3b4_1._state else local_t2p_l717_52e2ccf3b4_1.get()
        local_t2p_l718_7619bdef54_2 = local_t2p_l718_7619bdef54_2._value if not local_t2p_l718_7619bdef54_2._state else local_t2p_l718_7619bdef54_2.get()
        local_t2p_l719_923b901014_3 = local_t2p_l719_923b901014_3._value if not local_t2p_l719_923b901014_3._state else local_t2p_l719_923b901014_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_6996__6697686ef7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_835ed3e487d3, unit_a28d0c353178, unit_ac2a4879f67a, unit_d52fb743b474, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_6996__6697686ef7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_6996__6697686ef7 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "removed", True, True)
        local_t2p_l723_b1605f31d7_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dispose", False, True)
        local_t2p_l724_f6c3da6884_10 = value_10
        value_12 = local_t2p_l723_b1605f31d7_8
        value_13 = False
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14, True)
        value_16 = local_t2p_l724_f6c3da6884_10
        value_17 = local_t2p_l718_7619bdef54_2
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        local_t2p_l725_4c74794d5e_18 = value_18
        value_20 = local_t2p_l725_4c74794d5e_18
        value_21 = local_t2p_l719_923b901014_3
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_20, value_22, True)
        local_t2p_l726_e7c44aaf9c_23 = value_23
        value_25 = local_t2p_l725_4c74794d5e_18
        value_26 = local_t2p_l726_e7c44aaf9c_23
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_26, True)
        local_t2p_l727_e2574c6b2b_27 = value_27
        value_29 = local_t2p_l727_e2574c6b2b_27
        value_30 = local_t2p_l725_4c74794d5e_18
        value_31 = local_t2p_l726_e7c44aaf9c_23
        value_32 = local_t2p_l716_627dc18c6e_0
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l717_52e2ccf3b4_1
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l723_b1605f31d7_8
        value_37 = _Cell(value_36)
        def value_38(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_707_e6263ac987(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _Cell(value_39)
                value_41 = capture1._value if not capture1._state else capture1.get()
                value_42 = _storage._copy_e18b50ad06c684(value_41, True)
                value_43 = _Cell(value_42)
                value_44 = capture2._value if not capture2._state else capture2.get()
                value_45 = _Cell(value_44)
                return value_38(value_40, value_43, value_45)
            return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_707_e6263ac987, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_707_e6263ac987), (state, capture0, capture1, capture2,))
        value_46 = value_38(value_33, value_35, value_37)
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", True, True, value_46, True)
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l728_caa1846780_49 = _Cell(value_49)
        value_51 = local_t2p_l728_caa1846780_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_30, value_31, value_52, True)
        value_54 = value_53
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_54, True)
        value_56 = local_t2p_l716_627dc18c6e_0
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l723_b1605f31d7_8
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l724_f6c3da6884_10
        value_61 = _Cell(value_60)
        def value_62(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_723_83fb2590e2(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_63 = capture0._value if not capture0._state else capture0.get()
                value_64 = _Cell(value_63)
                value_65 = capture1._value if not capture1._state else capture1.get()
                value_66 = _Cell(value_65)
                value_67 = capture2._value if not capture2._state else capture2.get()
                value_68 = _Cell(value_67)
                return value_62(value_64, value_66, value_68)
            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_723_83fb2590e2, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_723_83fb2590e2), (state, capture0, capture1, capture2,))
        value_69 = value_62(value_57, value_59, value_61)
        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_69, True)
        return value_70
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_71
        return None
    except _Return as returned:
        return returned.value
