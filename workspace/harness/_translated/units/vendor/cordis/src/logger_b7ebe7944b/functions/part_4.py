# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_460_d5447ebdc4 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_460_d5447ebdc4(state, local_t2p_l336_38fbb941ca_0, local_t2p_l337_e2a8cb9c5b_1, local_t2p_l338_73e917c1d2_2, local_t2p_l339_697156627f_3, local_t2p_l340_8671252379_4, local_t2p_l341_e05c5baa67_5, local_t2p_l342_b343c6b969_6, local_t2p_l343_a5205c3b57_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_460_d5447ebdc4"
    if not _by_value:
        local_t2p_l336_38fbb941ca_0 = local_t2p_l336_38fbb941ca_0._value if not local_t2p_l336_38fbb941ca_0._state else local_t2p_l336_38fbb941ca_0.get()
        local_t2p_l337_e2a8cb9c5b_1 = local_t2p_l337_e2a8cb9c5b_1._value if not local_t2p_l337_e2a8cb9c5b_1._state else local_t2p_l337_e2a8cb9c5b_1.get()
        local_t2p_l338_73e917c1d2_2 = local_t2p_l338_73e917c1d2_2._value if not local_t2p_l338_73e917c1d2_2._state else local_t2p_l338_73e917c1d2_2.get()
        local_t2p_l339_697156627f_3 = local_t2p_l339_697156627f_3._value if not local_t2p_l339_697156627f_3._state else local_t2p_l339_697156627f_3.get()
        local_t2p_l340_8671252379_4 = local_t2p_l340_8671252379_4._value if not local_t2p_l340_8671252379_4._state else local_t2p_l340_8671252379_4.get()
        local_t2p_l341_e05c5baa67_5 = local_t2p_l341_e05c5baa67_5._value if not local_t2p_l341_e05c5baa67_5._state else local_t2p_l341_e05c5baa67_5.get()
        local_t2p_l343_a5205c3b57_7 = local_t2p_l343_a5205c3b57_7._value if not local_t2p_l343_a5205c3b57_7._state else local_t2p_l343_a5205c3b57_7.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_460_d5447ebdc4, unit_51fda80c043a, unit_ffc8b0d74469
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_460_d5447ebdc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_f as unit_ffc8b0d74469
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_460_d5447ebdc4 = True
    try:
        value_9 = local_t2p_l336_38fbb941ca_0
        value_10 = local_t2p_l337_e2a8cb9c5b_1
        value_11 = local_t2p_l338_73e917c1d2_2
        value_12 = local_t2p_l339_697156627f_3
        value_13 = local_t2p_l343_a5205c3b57_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l340_8671252379_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l341_e05c5baa67_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l343_a5205c3b57_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_19, 0.0, True)
        value_21 = unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_786_1a4901bb3f = False
def fn_vendor_cordis_src_logger_ts_t2p_call_786_1a4901bb3f(state, local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1, local_t2p_l404_5f22ac6c13_2, local_t2p_l405_1e5446f27f_3, local_t2p_l406_d8306e591d_4, local_t2p_l407_abe4c55afc_5, local_t2p_l408_0278637f05_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_786_1a4901bb3f"
    if not _by_value:
        local_t2p_l402_f15f260e94_0 = local_t2p_l402_f15f260e94_0._value if not local_t2p_l402_f15f260e94_0._state else local_t2p_l402_f15f260e94_0.get()
        local_t2p_l403_6b35d8057f_1 = local_t2p_l403_6b35d8057f_1._value if not local_t2p_l403_6b35d8057f_1._state else local_t2p_l403_6b35d8057f_1.get()
        local_t2p_l404_5f22ac6c13_2 = local_t2p_l404_5f22ac6c13_2._value if not local_t2p_l404_5f22ac6c13_2._state else local_t2p_l404_5f22ac6c13_2.get()
        local_t2p_l405_1e5446f27f_3 = local_t2p_l405_1e5446f27f_3._value if not local_t2p_l405_1e5446f27f_3._state else local_t2p_l405_1e5446f27f_3.get()
        local_t2p_l406_d8306e591d_4 = local_t2p_l406_d8306e591d_4._value if not local_t2p_l406_d8306e591d_4._state else local_t2p_l406_d8306e591d_4.get()
        local_t2p_l408_0278637f05_6 = local_t2p_l408_0278637f05_6._value if not local_t2p_l408_0278637f05_6._state else local_t2p_l408_0278637f05_6.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_786_1a4901bb3f, unit_c54183645c97
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_786_1a4901bb3f:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_3 as unit_c54183645c97
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_786_1a4901bb3f = True
    try:
        value_8 = local_t2p_l402_f15f260e94_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l403_6b35d8057f_1
        value_11 = local_t2p_l404_5f22ac6c13_2
        value_12 = local_t2p_l408_0278637f05_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l405_1e5446f27f_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l406_d8306e591d_4
        value_17 = _Cell(value_16)
        value_18 = unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_fn_7864__a7b71c2e2e(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7768__e787b0bf02 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_7768__e787b0bf02(state, local_t2p_l409_9f61996219_0, local_t2p_l410_988862de5b_1, local_t2p_l411_d1da75cbbd_2, local_t2p_l412_d6f2a82f83_3, local_t2p_l413_db0194291d_4, local_t2p_l414_2e85eb511f_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_7768__e787b0bf02"
    if not _by_value:
        local_t2p_l409_9f61996219_0 = local_t2p_l409_9f61996219_0._value if not local_t2p_l409_9f61996219_0._state else local_t2p_l409_9f61996219_0.get()
        local_t2p_l410_988862de5b_1 = local_t2p_l410_988862de5b_1._value if not local_t2p_l410_988862de5b_1._state else local_t2p_l410_988862de5b_1.get()
        local_t2p_l411_d1da75cbbd_2 = local_t2p_l411_d1da75cbbd_2._value if not local_t2p_l411_d1da75cbbd_2._state else local_t2p_l411_d1da75cbbd_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7768__e787b0bf02, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7768__e787b0bf02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_7768__e787b0bf02 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "id", False, True)
        local_t2p_l415_301f0c8f2d_7 = value_7
        value_9 = local_t2p_l415_301f0c8f2d_7
        value_10 = local_t2p_l410_988862de5b_1
        local_t2p_l416_80449e707c_10 = value_10
        value_12 = "_snExporter"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        local_t2p_l417_d86c330bbb_13 = value_13
        value_15 = local_t2p_l416_80449e707c_10
        value_16 = local_t2p_l417_d86c330bbb_13
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_15, value_16, True)
        value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_17, True)
        local_t2p_l418_86f5d81ddc_18 = value_18
        value_20 = local_t2p_l418_86f5d81ddc_18
        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_20, 1.0, True)
        local_t2p_l419_2e543eb58d_21 = value_21
        value_23 = local_t2p_l416_80449e707c_10
        value_24 = local_t2p_l417_d86c330bbb_13
        value_25 = local_t2p_l419_2e543eb58d_21
        value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_23, value_24, value_25, True, True)
        value_27 = local_t2p_l419_2e543eb58d_21
        value_28 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_28, True)
        value_30 = local_t2p_l410_988862de5b_1
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "exporters", True)
        local_t2p_l420_2323411c5e_31 = value_31
        value_33 = local_t2p_l420_2323411c5e_31
        value_34 = "set"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
        local_t2p_l421_8683cd7679_36 = value_36
        value_38 = local_t2p_l420_2323411c5e_31
        value_39 = local_t2p_l421_8683cd7679_36
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
        local_t2p_l422_e0d8907585_40 = value_40
        value_42 = local_t2p_l422_e0d8907585_40
        value_43 = local_t2p_l420_2323411c5e_31
        value_44 = local_t2p_l421_8683cd7679_36
        value_45 = local_t2p_l415_301f0c8f2d_7
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l411_d1da75cbbd_2
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_47, value_49], 2)
        local_t2p_l423_fc274b76e1_50 = _Cell(value_50)
        value_52 = local_t2p_l423_fc274b76e1_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_53, True)
        value_55 = value_54
        value_56 = local_t2p_l409_9f61996219_0
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l410_988862de5b_1
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l415_301f0c8f2d_7
        value_61 = _Cell(value_60)
        def value_62(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn_vendor_cordis_src_logger_ts_t2p_call_786_1a4901bb3f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_63 = capture0._value if not capture0._state else capture0.get()
                value_64 = _Cell(value_63)
                value_65 = capture1._value if not capture1._state else capture1.get()
                value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                value_67 = _Cell(value_66)
                value_68 = capture2._value if not capture2._state else capture2.get()
                value_69 = _Cell(value_68)
                return value_62(value_64, value_67, value_69)
            return _Function(fn_vendor_cordis_src_logger_ts_t2p_call_786_1a4901bb3f, invoke, clone, state._function_code(fn_vendor_cordis_src_logger_ts_t2p_call_786_1a4901bb3f), (state, capture0, capture1, capture2,))
        value_70 = value_62(value_57, value_59, value_61)
        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_70, True)
        return value_71
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_72
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716 = False
def fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716(state, local_t2p_l535_ce7ac7303c_0, local_t2p_l536_9efe786c56_1, local_t2p_l537_b6bbef3564_2, local_t2p_l538_5b7157ca52_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716"
    if not _by_value:
        local_t2p_l535_ce7ac7303c_0 = local_t2p_l535_ce7ac7303c_0._value if not local_t2p_l535_ce7ac7303c_0._state else local_t2p_l535_ce7ac7303c_0.get()
        local_t2p_l536_9efe786c56_1 = local_t2p_l536_9efe786c56_1._value if not local_t2p_l536_9efe786c56_1._state else local_t2p_l536_9efe786c56_1.get()
        local_t2p_l537_b6bbef3564_2 = local_t2p_l537_b6bbef3564_2._value if not local_t2p_l537_b6bbef3564_2._state else local_t2p_l537_b6bbef3564_2.get()
        local_t2p_l538_5b7157ca52_3 = local_t2p_l538_5b7157ca52_3._value if not local_t2p_l538_5b7157ca52_3._state else local_t2p_l538_5b7157ca52_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716, unit_360b8c955253, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_9 as unit_360b8c955253
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716 = True
    try:
        value_5 = local_t2p_l535_ce7ac7303c_0
        value_6 = local_t2p_l536_9efe786c56_1
        value_7 = local_t2p_l537_b6bbef3564_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l538_5b7157ca52_3
        value_10 = _Cell(value_9)
        value_11 = unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf = False
def fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_logger_ts_c16_5572____7a17683b34
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_logger_ts_defaultForma_6309a3e230 = False
def fn_vendor_cordis_src_logger_ts_defaultForma_6309a3e230(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_defaultForma_6309a3e230"
    global _linked_fn_vendor_cordis_src_logger_ts_defaultForma_6309a3e230, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_defaultForma_6309a3e230:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_defaultForma_6309a3e230 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defaultFormatters", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
