# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8 = False
def fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8(state) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8, unit_1b02ac5f846c, unit_2ae09099f07c, unit_2e5ff991553d, unit_3ab0ee1a2b48, unit_4d89f1d7a209, unit_73e301235121, unit_97e3fc1394c8, unit_98b689c1db8d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_ae8ac099c20e, unit_b23a9ebe5ff3, unit_d52fb743b474, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_d as unit_1b02ac5f846c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_b as unit_3ab0ee1a2b48
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8 = True
    try:
        value_1 = state.global_vendor_cordis_src_events_ts_EventsServic_a9c8fc015a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "EventsService", False, True)
        local_t2p_l9_48b1474cb7_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l10_bfb1783f2d_4 = value_4
        value_6 = local_t2p_l9_48b1474cb7_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_construc_bb2c3ec34f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_construc_bb2c3ec34f, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_construc_bb2c3ec34f), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l10_bfb1783f2d_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "EventsService", value_11, value_12, True)
        local_t2p_l11_3de17e38ad_13 = value_13
        value_15 = local_t2p_l11_3de17e38ad_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l12_ce5cecb714_16 = value_16
        value_18 = local_t2p_l12_ce5cecb714_16
        value_19 = local_t2p_l9_48b1474cb7_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_call_783_71489d1917(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_call_783_71489d1917, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_call_783_71489d1917), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_resolve", 2.0, value_24, True)
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_18, "_resolve", value_25, True)
        value_27 = local_t2p_l12_ce5cecb714_16
        value_28 = local_t2p_l9_48b1474cb7_2
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_events_ts_t2p_call_893_6e4786b6be(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(fn_vendor_cordis_src_events_ts_t2p_call_893_6e4786b6be, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_call_893_6e4786b6be), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "dispatch", 2.0, value_33, True)
        value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_27, "dispatch", value_34, True)
        value_36 = local_t2p_l12_ce5cecb714_16
        value_37 = local_t2p_l9_48b1474cb7_2
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1, argument2):
                return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_me_024ba137b9(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _Cell(value_40)
                return value_39(value_41)
            return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_me_024ba137b9, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_me_024ba137b9), (state, capture0,))
        value_42 = value_39(value_38)
        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "parallel", 0.0, value_42, True)
        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_36, "parallel", value_43, True)
        value_45 = local_t2p_l12_ce5cecb714_16
        value_46 = local_t2p_l9_48b1474cb7_2
        value_47 = _Cell(value_46)
        def value_48(capture0):
            def invoke(argument1, argument2):
                return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_call_103_f6b5ca741b(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_49 = capture0._value if not capture0._state else capture0.get()
                value_50 = _Cell(value_49)
                return value_48(value_50)
            return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_call_103_f6b5ca741b, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_call_103_f6b5ca741b), (state, capture0,))
        value_51 = value_48(value_47)
        value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "emit", 0.0, value_51, True)
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_45, "emit", value_52, True)
        value_54 = local_t2p_l12_ce5cecb714_16
        value_55 = local_t2p_l9_48b1474cb7_2
        value_56 = _Cell(value_55)
        def value_57(capture0):
            def invoke(argument1, argument2):
                return unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_me_b890764b98(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_58 = capture0._value if not capture0._state else capture0.get()
                value_59 = _Cell(value_58)
                return value_57(value_59)
            return _Function(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_me_b890764b98, invoke, clone, state._function_code(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_me_b890764b98), (state, capture0,))
        value_60 = value_57(value_56)
        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "serial", 0.0, value_60, True)
        value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_54, "serial", value_61, True)
        value_63 = local_t2p_l12_ce5cecb714_16
        value_64 = local_t2p_l9_48b1474cb7_2
        value_65 = _Cell(value_64)
        def value_66(capture0):
            def invoke(argument1, argument2):
                return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_115_f8bc6116c1(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_67 = capture0._value if not capture0._state else capture0.get()
                value_68 = _Cell(value_67)
                return value_66(value_68)
            return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_115_f8bc6116c1, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_115_f8bc6116c1), (state, capture0,))
        value_69 = value_66(value_65)
        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "bail", 0.0, value_69, True)
        value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_63, "bail", value_70, True)
        value_72 = local_t2p_l12_ce5cecb714_16
        value_73 = local_t2p_l9_48b1474cb7_2
        value_74 = _Cell(value_73)
        def value_75(capture0):
            def invoke(argument1, argument2):
                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_76 = capture0._value if not capture0._state else capture0.get()
                value_77 = _Cell(value_76)
                return value_75(value_77)
            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d), (state, capture0,))
        value_78 = value_75(value_74)
        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "waterfall", 0.0, value_78, True)
        value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_72, "waterfall", value_79, True)
        value_81 = local_t2p_l12_ce5cecb714_16
        value_82 = local_t2p_l9_48b1474cb7_2
        value_83 = _Cell(value_82)
        def value_84(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_events_ts_t2p_call_127_31813d9f6f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _Cell(value_85)
                return value_84(value_86)
            return _Function(fn_vendor_cordis_src_events_ts_t2p_call_127_31813d9f6f, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_call_127_31813d9f6f), (state, capture0,))
        value_87 = value_84(value_83)
        value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "register", 4.0, value_87, True)
        value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_81, "register", value_88, True)
        value_90 = local_t2p_l12_ce5cecb714_16
        value_91 = local_t2p_l9_48b1474cb7_2
        value_92 = _Cell(value_91)
        def value_93(capture0):
            def invoke(argument1, argument2):
                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_94 = capture0._value if not capture0._state else capture0.get()
                value_95 = _Cell(value_94)
                return value_93(value_95)
            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe), (state, capture0,))
        value_96 = value_93(value_92)
        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "unregister", 2.0, value_96, True)
        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_90, "unregister", value_97, True)
        value_99 = local_t2p_l12_ce5cecb714_16
        value_100 = local_t2p_l9_48b1474cb7_2
        value_101 = _Cell(value_100)
        def value_102(capture0):
            def invoke(argument1, argument2):
                return unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_call_139_cfe231a92e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_103 = capture0._value if not capture0._state else capture0.get()
                value_104 = _Cell(value_103)
                return value_102(value_104)
            return _Function(unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_call_139_cfe231a92e, invoke, clone, state._function_code(unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_call_139_cfe231a92e), (state, capture0,))
        value_105 = value_102(value_101)
        value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "on", 2.0, value_105, True)
        value_107 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_99, "on", value_106, True)
        value_108 = local_t2p_l12_ce5cecb714_16
        value_109 = local_t2p_l9_48b1474cb7_2
        value_110 = _Cell(value_109)
        def value_111(capture0):
            def invoke(argument1, argument2):
                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_147_2451bd785e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_112 = capture0._value if not capture0._state else capture0.get()
                value_113 = _Cell(value_112)
                return value_111(value_113)
            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_147_2451bd785e, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_147_2451bd785e), (state, capture0,))
        value_114 = value_111(value_110)
        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "once", 3.0, value_114, True)
        value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_108, "once", value_115, True)
        value_117 = local_t2p_l9_48b1474cb7_2
        value_118 = local_t2p_l11_3de17e38ad_13
        value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_117, value_118, True)
        value_120 = local_t2p_l11_3de17e38ad_13
        value_121 = value_120
        value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_121, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304 = False
def fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4, local_t2p_l33_2273933e52_5, local_t2p_l34_ff37ecc8ca_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
        local_t2p_l31_c45a39a612_3 = local_t2p_l31_c45a39a612_3._value if not local_t2p_l31_c45a39a612_3._state else local_t2p_l31_c45a39a612_3.get()
        local_t2p_l32_adacdc6612_4 = local_t2p_l32_adacdc6612_4._value if not local_t2p_l32_adacdc6612_4._state else local_t2p_l32_adacdc6612_4.get()
        local_t2p_l34_ff37ecc8ca_6 = local_t2p_l34_ff37ecc8ca_6._value if not local_t2p_l34_ff37ecc8ca_6._state else local_t2p_l34_ff37ecc8ca_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304, unit_51fda80c043a, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304 = True
    try:
        value_8 = local_t2p_l28_fa5f01525c_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l29_4c5d1997b2_1
        value_11 = local_t2p_l30_f4b3324412_2
        value_12 = local_t2p_l34_ff37ecc8ca_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l31_c45a39a612_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l32_adacdc6612_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l34_ff37ecc8ca_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_fn_8312__f0b1b1e3a3(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_9044__413d8702fb = False
def fn_vendor_cordis_src_events_ts_t2p_fn_9044__413d8702fb(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3, local_t2p_l103_c6600a5705_4, local_t2p_l104_7e36effbcb_5, local_t2p_l105_94afa48e74_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_9044__413d8702fb"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l100_b145b592de_1 = local_t2p_l100_b145b592de_1._value if not local_t2p_l100_b145b592de_1._state else local_t2p_l100_b145b592de_1.get()
        local_t2p_l101_11840e347f_2 = local_t2p_l101_11840e347f_2._value if not local_t2p_l101_11840e347f_2._state else local_t2p_l101_11840e347f_2.get()
        local_t2p_l105_94afa48e74_6 = local_t2p_l105_94afa48e74_6._value if not local_t2p_l105_94afa48e74_6._state else local_t2p_l105_94afa48e74_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9044__413d8702fb, unit_6c6a998cfa17, unit_ac2a4879f67a
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9044__413d8702fb:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_e as unit_6c6a998cfa17
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9044__413d8702fb = True
    try:
        value_8 = local_t2p_l99_92f082e013_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l100_b145b592de_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l101_11840e347f_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l105_94afa48e74_6
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                value_24 = capture3._value if not capture3._state else capture3.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                return value_16(value_18, value_21, value_23, value_26)
            return _Function(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99, invoke, clone, state._function_code(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99), (state, capture0, capture1, capture2, capture3,))
        value_27 = value_16(value_9, value_11, value_13, value_15)
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_27, True)
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_893_6e4786b6be = False
def fn_vendor_cordis_src_events_ts_t2p_call_893_6e4786b6be(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_893_6e4786b6be"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
        local_t2p_l138_ca7e7b6362_2 = local_t2p_l138_ca7e7b6362_2._value if not local_t2p_l138_ca7e7b6362_2._state else local_t2p_l138_ca7e7b6362_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_893_6e4786b6be, unit_51fda80c043a, unit_6c6a998cfa17
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_893_6e4786b6be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_e as unit_6c6a998cfa17
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_893_6e4786b6be = True
    try:
        value_4 = local_t2p_l136_ae846fa7aa_0
        value_5 = local_t2p_l137_81d478ef98_1
        value_6 = local_t2p_l138_ca7e7b6362_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l138_ca7e7b6362_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46(state, value_4, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_9761__9b25759a85 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_9761__9b25759a85(state, local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2, local_t2p_l167_539316a31d_3, local_t2p_l168_b0cb593167_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_9761__9b25759a85"
    if not _by_value:
        local_t2p_l168_b0cb593167_4 = local_t2p_l168_b0cb593167_4._value if not local_t2p_l168_b0cb593167_4._state else local_t2p_l168_b0cb593167_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9761__9b25759a85, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9761__9b25759a85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9761__9b25759a85 = True
    try:
        value_6 = local_t2p_l168_b0cb593167_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "status", True)
        value_8 = "rejected"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_79fdc6189a = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_79fdc6189a(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_79fdc6189a"
    if not _by_value:
        local_t2p_l261_2cf8e99793_0 = local_t2p_l261_2cf8e99793_0._value if not local_t2p_l261_2cf8e99793_0._state else local_t2p_l261_2cf8e99793_0.get()
        local_t2p_l262_1a84a42345_1 = local_t2p_l262_1a84a42345_1._value if not local_t2p_l262_1a84a42345_1._state else local_t2p_l262_1a84a42345_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_79fdc6189a, unit_930ccb153bdb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_79fdc6189a:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_2 as unit_930ccb153bdb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_79fdc6189a = True
    try:
        value_3 = local_t2p_l262_1a84a42345_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "thisArg_9514", "thisArg", False, True)
        value_5 = local_t2p_l262_1a84a42345_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "hooks_9523", "hooks", False, True)
        value_7 = local_t2p_l262_1a84a42345_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "name_9530", "name", False, True)
        value_9 = local_t2p_l262_1a84a42345_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, "results_9580", "results", False, True)
        value_11 = local_t2p_l262_1a84a42345_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_11, "errors_9737", "errors", False, True)
        value_13 = local_t2p_l262_1a84a42345_1
        value_14 = local_t2p_l261_2cf8e99793_0
        value_15 = _Cell(value_14)
        def value_16(capture0):
            def invoke(argument1):
                return unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_94_8ae02b1009(state, capture0, _Cell(argument1))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                return value_16(value_18)
            return _Function(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_94_8ae02b1009, invoke, clone, state._function_code(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_94_8ae02b1009), (state, capture0,))
        value_19 = value_16(value_15)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_081a70643f = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_081a70643f(state, local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_081a70643f"
    if not _by_value:
        local_t2p_l345_3f7dd99a61_0 = local_t2p_l345_3f7dd99a61_0._value if not local_t2p_l345_3f7dd99a61_0._state else local_t2p_l345_3f7dd99a61_0.get()
        local_t2p_l346_6915abd1f2_1 = local_t2p_l346_6915abd1f2_1._value if not local_t2p_l346_6915abd1f2_1._state else local_t2p_l346_6915abd1f2_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_081a70643f, unit_a28d0c353178, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_081a70643f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_081a70643f = True
    try:
        value_3 = local_t2p_l346_6915abd1f2_1
        value_4 = local_t2p_l346_6915abd1f2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "result_11183", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l346_6915abd1f2_1
        value_8 = local_t2p_l345_3f7dd99a61_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_4fe1b1138b(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_4fe1b1138b, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_4fe1b1138b), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_131_3640b1c123 = False
def fn_vendor_cordis_src_events_ts_t2p_call_131_3640b1c123(state, local_t2p_l536_9efe786c56_0, local_t2p_l537_b6bbef3564_1, local_t2p_l538_5b7157ca52_2, local_t2p_l539_8d81df9e6d_3, local_t2p_l540_bee0969299_4, local_t2p_l541_21c83f85b0_5, local_t2p_l542_38d677de85_6, local_t2p_l543_2f6cc98940_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_131_3640b1c123"
    if not _by_value:
        local_t2p_l536_9efe786c56_0 = local_t2p_l536_9efe786c56_0._value if not local_t2p_l536_9efe786c56_0._state else local_t2p_l536_9efe786c56_0.get()
        local_t2p_l537_b6bbef3564_1 = local_t2p_l537_b6bbef3564_1._value if not local_t2p_l537_b6bbef3564_1._state else local_t2p_l537_b6bbef3564_1.get()
        local_t2p_l538_5b7157ca52_2 = local_t2p_l538_5b7157ca52_2._value if not local_t2p_l538_5b7157ca52_2._state else local_t2p_l538_5b7157ca52_2.get()
        local_t2p_l539_8d81df9e6d_3 = local_t2p_l539_8d81df9e6d_3._value if not local_t2p_l539_8d81df9e6d_3._state else local_t2p_l539_8d81df9e6d_3.get()
        local_t2p_l540_bee0969299_4 = local_t2p_l540_bee0969299_4._value if not local_t2p_l540_bee0969299_4._state else local_t2p_l540_bee0969299_4.get()
        local_t2p_l541_21c83f85b0_5 = local_t2p_l541_21c83f85b0_5._value if not local_t2p_l541_21c83f85b0_5._state else local_t2p_l541_21c83f85b0_5.get()
        local_t2p_l543_2f6cc98940_7 = local_t2p_l543_2f6cc98940_7._value if not local_t2p_l543_2f6cc98940_7._state else local_t2p_l543_2f6cc98940_7.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_3640b1c123, unit_97e3fc1394c8
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_3640b1c123:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_3640b1c123 = True
    try:
        value_9 = local_t2p_l536_9efe786c56_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l537_b6bbef3564_1
        value_12 = local_t2p_l538_5b7157ca52_2
        value_13 = local_t2p_l539_8d81df9e6d_3
        value_14 = local_t2p_l543_2f6cc98940_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l540_bee0969299_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l541_21c83f85b0_5
        value_19 = _Cell(value_18)
        value_20 = unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_fn_13119_3dcab44836(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_127_31813d9f6f = False
def fn_vendor_cordis_src_events_ts_t2p_call_127_31813d9f6f(state, local_t2p_l586_d888c7611e_0, local_t2p_l587_ef53ba7415_1, local_t2p_l588_bc059e6636_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_127_31813d9f6f"
    if not _by_value:
        local_t2p_l586_d888c7611e_0 = local_t2p_l586_d888c7611e_0._value if not local_t2p_l586_d888c7611e_0._state else local_t2p_l586_d888c7611e_0.get()
        local_t2p_l587_ef53ba7415_1 = local_t2p_l587_ef53ba7415_1._value if not local_t2p_l587_ef53ba7415_1._state else local_t2p_l587_ef53ba7415_1.get()
        local_t2p_l588_bc059e6636_2 = local_t2p_l588_bc059e6636_2._value if not local_t2p_l588_bc059e6636_2._state else local_t2p_l588_bc059e6636_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_127_31813d9f6f, unit_51fda80c043a, unit_98b689c1db8d
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_127_31813d9f6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_127_31813d9f6f = True
    try:
        value_4 = local_t2p_l586_d888c7611e_0
        value_5 = local_t2p_l587_ef53ba7415_1
        value_6 = local_t2p_l588_bc059e6636_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l588_bc059e6636_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = local_t2p_l588_bc059e6636_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 2.0, True)
        value_12 = local_t2p_l588_bc059e6636_2
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 3.0, True)
        value_14 = unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a(state, value_4, value_5, value_7, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de = False
def fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de(state, local_t2p_l729_b24802e782_0, local_t2p_l730_a369769739_1, local_t2p_l731_e461b371ea_2, local_t2p_l732_e28acc78b3_3, local_t2p_l733_6213e045f8_4, local_t2p_l734_5594816b35_5, local_t2p_l735_f2e3b34d93_6, local_t2p_l736_ceda6febf0_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de"
    if not _by_value:
        local_t2p_l729_b24802e782_0 = local_t2p_l729_b24802e782_0._value if not local_t2p_l729_b24802e782_0._state else local_t2p_l729_b24802e782_0.get()
        local_t2p_l730_a369769739_1 = local_t2p_l730_a369769739_1._value if not local_t2p_l730_a369769739_1._state else local_t2p_l730_a369769739_1.get()
        local_t2p_l731_e461b371ea_2 = local_t2p_l731_e461b371ea_2._value if not local_t2p_l731_e461b371ea_2._state else local_t2p_l731_e461b371ea_2.get()
        local_t2p_l732_e28acc78b3_3 = local_t2p_l732_e28acc78b3_3._value if not local_t2p_l732_e28acc78b3_3._state else local_t2p_l732_e28acc78b3_3.get()
        local_t2p_l733_6213e045f8_4 = local_t2p_l733_6213e045f8_4._value if not local_t2p_l733_6213e045f8_4._state else local_t2p_l733_6213e045f8_4.get()
        local_t2p_l734_5594816b35_5 = local_t2p_l734_5594816b35_5._value if not local_t2p_l734_5594816b35_5._state else local_t2p_l734_5594816b35_5.get()
        local_t2p_l736_ceda6febf0_7 = local_t2p_l736_ceda6febf0_7._value if not local_t2p_l736_ceda6febf0_7._state else local_t2p_l736_ceda6febf0_7.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de, unit_1b02ac5f846c
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_d as unit_1b02ac5f846c
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de = True
    try:
        value_9 = local_t2p_l729_b24802e782_0
        value_10 = local_t2p_l730_a369769739_1
        value_11 = local_t2p_l731_e461b371ea_2
        value_12 = local_t2p_l732_e28acc78b3_3
        value_13 = local_t2p_l736_ceda6febf0_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l733_6213e045f8_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l734_5594816b35_5
        value_18 = _Cell(value_17)
        value_19 = unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_fn_6996__6697686ef7(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value
