# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_fn_9867__8d1cc8b638 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_9867__8d1cc8b638(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_9867__8d1cc8b638"
    if not _by_value:
        local_t2p_l149_a3697c3e83_4 = local_t2p_l149_a3697c3e83_4._value if not local_t2p_l149_a3697c3e83_4._state else local_t2p_l149_a3697c3e83_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9867__8d1cc8b638, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9867__8d1cc8b638:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9867__8d1cc8b638 = True
    try:
        value_6 = local_t2p_l149_a3697c3e83_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "reason", True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a = False
def fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a"
    if not _by_value:
        local_t2p_l208_22c452a454_0 = local_t2p_l208_22c452a454_0._value if not local_t2p_l208_22c452a454_0._state else local_t2p_l208_22c452a454_0.get()
        local_t2p_l209_724b6680cc_1 = local_t2p_l209_724b6680cc_1._value if not local_t2p_l209_724b6680cc_1._state else local_t2p_l209_724b6680cc_1.get()
        local_t2p_l210_0f00f135c2_2 = local_t2p_l210_0f00f135c2_2._value if not local_t2p_l210_0f00f135c2_2._state else local_t2p_l210_0f00f135c2_2.get()
        local_t2p_l211_804722c2e7_3 = local_t2p_l211_804722c2e7_3._value if not local_t2p_l211_804722c2e7_3._state else local_t2p_l211_804722c2e7_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a, unit_2ae09099f07c, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a = True
    try:
        value_5 = local_t2p_l211_804722c2e7_3
        value_6 = local_t2p_l208_22c452a454_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l209_724b6680cc_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l210_0f00f135c2_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_96_daa1ed5f06(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                value_17 = capture2._value if not capture2._state else capture2.get()
                value_18 = _Cell(value_17)
                return value_12(value_14, value_16, value_18)
            return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_96_daa1ed5f06, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_96_daa1ed5f06), (state, capture0, capture1, capture2,))
        value_19 = value_12(value_7, value_9, value_11)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_96839a75eb = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_96839a75eb(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_96839a75eb"
    if not _by_value:
        local_t2p_l263_8a9df07565_0 = local_t2p_l263_8a9df07565_0._value if not local_t2p_l263_8a9df07565_0._state else local_t2p_l263_8a9df07565_0.get()
        local_t2p_l264_f5e4a8caf5_1 = local_t2p_l264_f5e4a8caf5_1._value if not local_t2p_l264_f5e4a8caf5_1._state else local_t2p_l264_f5e4a8caf5_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_96839a75eb, unit_a28d0c353178, unit_f04bce8feb40
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_96839a75eb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_96839a75eb = True
    try:
        value_3 = local_t2p_l264_f5e4a8caf5_1
        value_4 = local_t2p_l264_f5e4a8caf5_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "args_9488", value_5, True)
        value_7 = local_t2p_l264_f5e4a8caf5_1
        value_8 = local_t2p_l263_8a9df07565_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_94_79fdc6189a(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_94_79fdc6189a, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_94_79fdc6189a), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_me_024ba137b9 = False
def fn_vendor_cordis_src_events_ts_t2p_async_me_024ba137b9(state, local_t2p_l267_652bd99482_0, local_t2p_l268_7121389634_1, local_t2p_l269_2fffba3d24_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_me_024ba137b9"
    if not _by_value:
        local_t2p_l267_652bd99482_0 = local_t2p_l267_652bd99482_0._value if not local_t2p_l267_652bd99482_0._state else local_t2p_l267_652bd99482_0.get()
        local_t2p_l268_7121389634_1 = local_t2p_l268_7121389634_1._value if not local_t2p_l268_7121389634_1._state else local_t2p_l268_7121389634_1.get()
        local_t2p_l269_2fffba3d24_2 = local_t2p_l269_2fffba3d24_2._value if not local_t2p_l269_2fffba3d24_2._state else local_t2p_l269_2fffba3d24_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_me_024ba137b9, unit_3ab0ee1a2b48, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_me_024ba137b9:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_b as unit_3ab0ee1a2b48
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_me_024ba137b9 = True
    try:
        value_4 = local_t2p_l268_7121389634_1
        value_5 = local_t2p_l269_2fffba3d24_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l270_e75ef8568a_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l270_e75ef8568a_6
                value_11 = local_t2p_l269_2fffba3d24_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:9485:9499:parameterInput", value_12, True)
                value_14 = local_t2p_l270_e75ef8568a_6
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_14, "args_9488", "args", True, True)
                value_16 = local_t2p_l270_e75ef8568a_6
                value_17 = local_t2p_l267_652bd99482_0
                value_18 = _Cell(value_17)
                def value_19(capture0):
                    def invoke(argument1):
                        return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_94_77b6ddd060(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0._value if not capture0._state else capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_94_77b6ddd060, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_94_77b6ddd060), (state, capture0,))
                value_22 = value_19(value_18)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_22, True)
                raise _Return(value_23)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l271_bf8de92c10_23 = _Cell(value_9.value)
                    value_25 = local_t2p_l270_e75ef8568a_6
                    value_26 = local_t2p_l271_bf8de92c10_23._value if not local_t2p_l271_bf8de92c10_23._state else local_t2p_l271_bf8de92c10_23.get()
                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_25, value_26, True)
                    value_28 = local_t2p_l270_e75ef8568a_6
                    value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_28, True)
                    raise _Return(value_29)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c = False
def fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c(state, local_t2p_l282_eccd916f33_0, local_t2p_l283_a60f7df81f_1, local_t2p_l284_dfa7d30a39_2, local_t2p_l285_2425caa580_3, local_t2p_l286_8dc26dbca8_4, local_t2p_l287_01dde00aec_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c"
    if not _by_value:
        local_t2p_l282_eccd916f33_0 = local_t2p_l282_eccd916f33_0._value if not local_t2p_l282_eccd916f33_0._state else local_t2p_l282_eccd916f33_0.get()
        local_t2p_l283_a60f7df81f_1 = local_t2p_l283_a60f7df81f_1._value if not local_t2p_l283_a60f7df81f_1._state else local_t2p_l283_a60f7df81f_1.get()
        local_t2p_l284_dfa7d30a39_2 = local_t2p_l284_dfa7d30a39_2._value if not local_t2p_l284_dfa7d30a39_2._state else local_t2p_l284_dfa7d30a39_2.get()
        local_t2p_l285_2425caa580_3 = local_t2p_l285_2425caa580_3._value if not local_t2p_l285_2425caa580_3._state else local_t2p_l285_2425caa580_3.get()
        local_t2p_l287_01dde00aec_5 = local_t2p_l287_01dde00aec_5._value if not local_t2p_l287_01dde00aec_5._state else local_t2p_l287_01dde00aec_5.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c, unit_1b02ac5f846c, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_d as unit_1b02ac5f846c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c = True
    try:
        value_7 = local_t2p_l282_eccd916f33_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l283_a60f7df81f_1
        value_10 = local_t2p_l287_01dde00aec_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l284_dfa7d30a39_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l285_2425caa580_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l287_01dde00aec_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_fn_10635_48ad948644(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c(state, local_t2p_l394_ee865972b1_0, local_t2p_l395_a63f6b0a08_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c"
    if not _by_value:
        local_t2p_l394_ee865972b1_0 = local_t2p_l394_ee865972b1_0._value if not local_t2p_l394_ee865972b1_0._state else local_t2p_l394_ee865972b1_0.get()
        local_t2p_l395_a63f6b0a08_1 = local_t2p_l395_a63f6b0a08_1._value if not local_t2p_l395_a63f6b0a08_1._state else local_t2p_l395_a63f6b0a08_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c, unit_0dd3dce74113, unit_a28d0c353178, unit_ae8ac099c20e, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c = True
    try:
        value_3 = local_t2p_l395_a63f6b0a08_1
        value_4 = local_t2p_l395_a63f6b0a08_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_3, "@t2:async:11057:11073:arrayPattern", value_6, True)
        value_8 = local_t2p_l395_a63f6b0a08_1
        value_9 = local_t2p_l394_ee865972b1_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_11_bef3aa6197(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_11_bef3aa6197, invoke, clone, state._function_code(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_11_bef3aa6197), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_8, value_14, True)
        value_16 = local_t2p_l395_a63f6b0a08_1
        value_17 = local_t2p_l394_ee865972b1_0
        value_18 = _Cell(value_17)
        def value_19(capture0):
            def invoke(argument1):
                return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee(state, capture0, _Cell(argument1))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                return value_19(value_21)
            return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee), (state, capture0,))
        value_22 = value_19(value_18)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_115_f8bc6116c1 = False
def fn_vendor_cordis_src_events_ts_t2p_call_115_f8bc6116c1(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_115_f8bc6116c1"
    if not _by_value:
        local_t2p_l442_981916214f_0 = local_t2p_l442_981916214f_0._value if not local_t2p_l442_981916214f_0._state else local_t2p_l442_981916214f_0.get()
        local_t2p_l443_7cdff1acde_1 = local_t2p_l443_7cdff1acde_1._value if not local_t2p_l443_7cdff1acde_1._state else local_t2p_l443_7cdff1acde_1.get()
        local_t2p_l444_0c7325cf67_2 = local_t2p_l444_0c7325cf67_2._value if not local_t2p_l444_0c7325cf67_2._state else local_t2p_l444_0c7325cf67_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_115_f8bc6116c1, unit_0dd3dce74113, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_115_f8bc6116c1:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_115_f8bc6116c1 = True
    try:
        value_4 = local_t2p_l442_981916214f_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l443_7cdff1acde_1
        value_7 = local_t2p_l444_0c7325cf67_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_7, 0.0, True)
        value_9 = unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_12537_6ae85162a5 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_12537_6ae85162a5(state, local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, local_t2p_l447_55e12650b7_2, local_t2p_l448_5962b1b3fa_3, local_t2p_l449_a4336b834a_4, local_t2p_l450_ac16e4845a_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_12537_6ae85162a5"
    if not _by_value:
        local_t2p_l446_a340583acc_1 = local_t2p_l446_a340583acc_1._value if not local_t2p_l446_a340583acc_1._state else local_t2p_l446_a340583acc_1.get()
        local_t2p_l447_55e12650b7_2 = local_t2p_l447_55e12650b7_2._value if not local_t2p_l447_55e12650b7_2._state else local_t2p_l447_55e12650b7_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12537_6ae85162a5, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12537_6ae85162a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12537_6ae85162a5 = True
    try:
        value_7 = local_t2p_l447_55e12650b7_2
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_11 = "next() called multiple times"
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
            value_13 = _Cell(value_12)
            value_14 = _Vector([value_13], 1)
            local_t2p_l451_be64301109_14 = _Cell(value_14)
            value_16 = local_t2p_l451_be64301109_14
            value_17 = value_16
            value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_10, value_17, True)
            raise _Thrown("_exception_e18b50ad06c684", value_18, True)
        else:
            pass
        value_19 = True
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        local_t2p_l452_bb5b1c697e_20 = value_20
        value_22 = local_t2p_l447_55e12650b7_2
        value_23 = local_t2p_l452_bb5b1c697e_20
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_22, value_23, True)
        value_25 = local_t2p_l452_bb5b1c697e_20
        value_26 = value_25
        value_27 = value_26
        value_28 = local_t2p_l446_a340583acc_1
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = _Vector([], 0)
        local_t2p_l453_89415d9cf4_31 = _Cell(value_31)
        value_33 = local_t2p_l453_89415d9cf4_31
        value_34 = value_33
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_29, value_30, value_34, "dispatch", True, True)
        raise _Return(value_35)
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_36)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_13119_3dcab44836 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_13119_3dcab44836(state, local_t2p_l525_a3d70e171d_0, local_t2p_l526_573d1a5220_1, local_t2p_l527_e0c5459c24_2, local_t2p_l528_c499f3437c_3, local_t2p_l529_e1ecbfe862_4, local_t2p_l530_ba9203539e_5, local_t2p_l531_fc838e851f_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_13119_3dcab44836"
    if not _by_value:
        local_t2p_l526_573d1a5220_1 = local_t2p_l526_573d1a5220_1._value if not local_t2p_l526_573d1a5220_1._state else local_t2p_l526_573d1a5220_1.get()
        local_t2p_l527_e0c5459c24_2 = local_t2p_l527_e0c5459c24_2._value if not local_t2p_l527_e0c5459c24_2._state else local_t2p_l527_e0c5459c24_2.get()
        local_t2p_l528_c499f3437c_3 = local_t2p_l528_c499f3437c_3._value if not local_t2p_l528_c499f3437c_3._state else local_t2p_l528_c499f3437c_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_13119_3dcab44836, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_13119_3dcab44836:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_13119_3dcab44836 = True
    try:
        value_8 = local_t2p_l526_573d1a5220_1
        local_t2p_l532_691e756ac2_8 = value_8
        value_10 = local_t2p_l532_691e756ac2_8
        value_11 = "unregister"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l533_ecda6dd5e5_13 = value_13
        value_15 = local_t2p_l532_691e756ac2_8
        value_16 = local_t2p_l533_ecda6dd5e5_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l534_4bfc2a95c8_17 = value_17
        value_19 = local_t2p_l534_4bfc2a95c8_17
        value_20 = local_t2p_l532_691e756ac2_8
        value_21 = local_t2p_l533_ecda6dd5e5_13
        value_22 = local_t2p_l527_e0c5459c24_2
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l528_c499f3437c_3
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_23, value_26], 2)
        local_t2p_l535_ce7ac7303c_27 = _Cell(value_27)
        value_29 = local_t2p_l535_ce7ac7303c_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_30, True)
        value_32 = value_31
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_f23662c59f = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_f23662c59f(state, local_t2p_l609_8eb6f84026_0, local_t2p_l610_8fcb7e5587_1, local_t2p_l611_023b6f0a0f_2, local_t2p_l612_762577214f_3, local_t2p_l613_d8b1291d46_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_f23662c59f"
    if not _by_value:
        local_t2p_l610_8fcb7e5587_1 = local_t2p_l610_8fcb7e5587_1._value if not local_t2p_l610_8fcb7e5587_1._state else local_t2p_l610_8fcb7e5587_1.get()
        local_t2p_l611_023b6f0a0f_2 = local_t2p_l611_023b6f0a0f_2._value if not local_t2p_l611_023b6f0a0f_2._state else local_t2p_l611_023b6f0a0f_2.get()
        local_t2p_l613_d8b1291d46_4 = local_t2p_l613_d8b1291d46_4._value if not local_t2p_l613_d8b1291d46_4._state else local_t2p_l613_d8b1291d46_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_f23662c59f, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_f23662c59f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_f23662c59f = True
    try:
        value_6 = local_t2p_l613_d8b1291d46_4
        local_t2p_l614_a15f3c9119_6 = value_6
        value_8 = local_t2p_l614_a15f3c9119_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l615_35d3ad9da5_12 = value_12
            value_14 = local_t2p_l615_35d3ad9da5_12
            value_15 = value_14
            value_11 = value_15
        else:
            value_16 = local_t2p_l614_a15f3c9119_6
            value_11 = value_16
        value_17 = value_11
        local_t2p_l616_95e6760c10_17 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l617_d121c3d9aa_19 = value_19
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "label", False, True)
        local_t2p_l618_d76d2823e2_21 = value_21
        value_23 = local_t2p_l610_8fcb7e5587_1
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "ctx", True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "fiber", True)
        local_t2p_l619_1075a75d17_25 = value_25
        value_27 = local_t2p_l619_1075a75d17_25
        value_28 = "assertLive"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l620_e3a4465859_30 = value_30
        value_32 = local_t2p_l619_1075a75d17_25
        value_33 = local_t2p_l620_e3a4465859_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l621_978a7447ec_34 = value_34
        value_36 = local_t2p_l621_978a7447ec_34
        value_37 = local_t2p_l619_1075a75d17_25
        value_38 = local_t2p_l620_e3a4465859_30
        value_39 = _Vector([], 0)
        local_t2p_l622_45ac3b43a3_39 = _Cell(value_39)
        value_41 = local_t2p_l622_45ac3b43a3_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_42, True)
        value_44 = value_43
        value_45 = local_t2p_l610_8fcb7e5587_1
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "ctx", True)
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "reflect", True)
        local_t2p_l623_9ee99d117b_47 = value_47
        value_49 = local_t2p_l623_9ee99d117b_47
        value_50 = "bind"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_49, value_51, True)
        local_t2p_l624_a8286437f2_52 = value_52
        value_54 = local_t2p_l623_9ee99d117b_47
        value_55 = local_t2p_l624_a8286437f2_52
        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_54, value_55, True)
        local_t2p_l625_0c37b66775_56 = value_56
        value_58 = local_t2p_l625_0c37b66775_56
        value_59 = local_t2p_l623_9ee99d117b_47
        value_60 = local_t2p_l624_a8286437f2_52
        value_61 = local_t2p_l612_762577214f_3._value if not local_t2p_l612_762577214f_3._state else local_t2p_l612_762577214f_3.get()
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_62], 1)
        local_t2p_l626_61cc1c48af_63 = _Cell(value_63)
        value_65 = local_t2p_l626_61cc1c48af_63
        value_66 = value_65
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_58, value_59, value_60, value_66, True)
        value_68 = value_67
        local_t2p_l627_ec02110cf1_68 = value_68
        value_70 = local_t2p_l627_ec02110cf1_68
        local_t2p_l612_762577214f_3._value = value_70
        local_t2p_l612_762577214f_3._state = 0
        value_71 = local_t2p_l627_ec02110cf1_68
        value_72 = value_71
        value_73 = value_72
        value_74 = local_t2p_l617_d121c3d9aa_19
        value_75 = local_t2p_l610_8fcb7e5587_1
        local_t2p_l628_7e537a3793_75 = value_75
        value_77 = local_t2p_l628_7e537a3793_75
        value_78 = "bail"
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_77, value_79, True)
        local_t2p_l629_84820646ce_80 = value_80
        value_82 = local_t2p_l628_7e537a3793_75
        value_83 = local_t2p_l629_84820646ce_80
        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_82, value_83, True)
        local_t2p_l630_3cf3c6f06c_84 = value_84
        value_86 = local_t2p_l630_3cf3c6f06c_84
        value_87 = local_t2p_l628_7e537a3793_75
        value_88 = local_t2p_l629_84820646ce_80
        value_89 = local_t2p_l610_8fcb7e5587_1
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "ctx", True)
        value_91 = _Cell(value_90)
        value_92 = "internal/listener"
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
        value_94 = _Cell(value_93)
        value_95 = local_t2p_l611_023b6f0a0f_2
        value_96 = _Cell(value_95)
        value_97 = local_t2p_l612_762577214f_3._value if not local_t2p_l612_762577214f_3._state else local_t2p_l612_762577214f_3.get()
        value_98 = _Cell(value_97)
        value_99 = local_t2p_l616_95e6760c10_17
        value_100 = _Cell(value_99)
        value_101 = _Vector([value_91, value_94, value_96, value_98, value_100], 5)
        local_t2p_l631_a651988f89_101 = _Cell(value_101)
        value_103 = local_t2p_l631_a651988f89_101
        value_104 = value_103
        value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_86, value_87, value_88, value_104, True)
        value_106 = value_105
        value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_106, True)
        value_108 = local_t2p_l617_d121c3d9aa_19
        value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_109, True)
        if value_110:
            value_111 = local_t2p_l617_d121c3d9aa_19
            value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111, True)
            return value_112
        else:
            pass
        value_113 = local_t2p_l618_d76d2823e2_21
        value_114 = "ctx.on("
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
        value_116 = local_t2p_l611_023b6f0a0f_2
        value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_116, True)
        value_118 = value_117
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
        value_120 = "string"
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
        value_122 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_119, value_121, True)
        value_123 = value_122
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_124, True)
        if value_125:
            value_127 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
            local_t2p_l632_8be0073996_127 = value_127
            value_129 = local_t2p_l632_8be0073996_127
            value_130 = "stringify"
            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
            value_132 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_129, value_131, True)
            local_t2p_l633_e0a42c7c9f_132 = value_132
            value_134 = local_t2p_l632_8be0073996_127
            value_135 = local_t2p_l633_e0a42c7c9f_132
            value_136 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_134, value_135, True)
            local_t2p_l634_a026369f9e_136 = value_136
            value_138 = local_t2p_l634_a026369f9e_136
            value_139 = local_t2p_l632_8be0073996_127
            value_140 = local_t2p_l633_e0a42c7c9f_132
            value_141 = local_t2p_l611_023b6f0a0f_2
            value_142 = _Cell(value_141)
            value_143 = _Vector([value_142], 1)
            local_t2p_l635_82f0ee5a18_143 = _Cell(value_143)
            value_145 = local_t2p_l635_82f0ee5a18_143
            value_146 = value_145
            value_147 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_138, value_139, value_140, value_146, True)
            value_148 = value_147
            value_126 = value_148
        else:
            value_149 = local_t2p_l611_023b6f0a0f_2
            local_t2p_l636_6650c94c34_149 = value_149
            value_151 = local_t2p_l636_6650c94c34_149
            value_152 = "toString"
            value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
            value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_151, value_153, True)
            local_t2p_l637_47b830c661_154 = value_154
            value_156 = local_t2p_l636_6650c94c34_149
            value_157 = local_t2p_l637_47b830c661_154
            value_158 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_156, value_157, True)
            local_t2p_l638_6444e06f1d_158 = value_158
            value_160 = local_t2p_l638_6444e06f1d_158
            value_161 = local_t2p_l636_6650c94c34_149
            value_162 = local_t2p_l637_47b830c661_154
            value_163 = _Vector([], 0)
            local_t2p_l639_d53044111a_163 = _Cell(value_163)
            value_165 = local_t2p_l639_d53044111a_163
            value_166 = value_165
            value_167 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_160, value_161, value_162, value_166, True)
            value_168 = value_167
            value_126 = value_168
        value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_126, True)
        value_170 = ")"
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
        value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_169, value_171, True)
        value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_115, value_172, True)
        value_174 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_113, value_173, True)
        value_175 = local_t2p_l610_8fcb7e5587_1
        local_t2p_l640_85f8367caa_175 = value_175
        value_177 = local_t2p_l640_85f8367caa_175
        value_178 = "register"
        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
        value_180 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_177, value_179, True)
        local_t2p_l641_85da2fe7a1_180 = value_180
        value_182 = local_t2p_l640_85f8367caa_175
        value_183 = local_t2p_l641_85da2fe7a1_180
        value_184 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_182, value_183, True)
        local_t2p_l642_998f1173c8_184 = value_184
        value_186 = local_t2p_l642_998f1173c8_184
        value_187 = local_t2p_l640_85f8367caa_175
        value_188 = local_t2p_l641_85da2fe7a1_180
        value_189 = local_t2p_l618_d76d2823e2_21
        value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189, True)
        value_191 = _Cell(value_190)
        value_192 = local_t2p_l611_023b6f0a0f_2
        value_193 = _Cell(value_192)
        value_194 = local_t2p_l612_762577214f_3._value if not local_t2p_l612_762577214f_3._state else local_t2p_l612_762577214f_3.get()
        value_195 = _Cell(value_194)
        value_196 = local_t2p_l616_95e6760c10_17
        value_197 = _Cell(value_196)
        value_198 = _Vector([value_191, value_193, value_195, value_197], 4)
        local_t2p_l643_9b82357b6d_198 = _Cell(value_198)
        value_200 = local_t2p_l643_9b82357b6d_198
        value_201 = value_200
        value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_186, value_187, value_188, value_201, True)
        value_203 = value_202
        return value_203
        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_204
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_68cdaa9c34 = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_68cdaa9c34(state, local_t2p_l667_78a377b956_0, local_t2p_l668_105b601752_1, local_t2p_l669_b5eb9cb06d_2, local_t2p_l670_82db0306ec_3, local_t2p_l671_de96e09137_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_68cdaa9c34"
    if not _by_value:
        local_t2p_l667_78a377b956_0 = local_t2p_l667_78a377b956_0._value if not local_t2p_l667_78a377b956_0._state else local_t2p_l667_78a377b956_0.get()
        local_t2p_l668_105b601752_1 = local_t2p_l668_105b601752_1._value if not local_t2p_l668_105b601752_1._state else local_t2p_l668_105b601752_1.get()
        local_t2p_l669_b5eb9cb06d_2 = local_t2p_l669_b5eb9cb06d_2._value if not local_t2p_l669_b5eb9cb06d_2._state else local_t2p_l669_b5eb9cb06d_2.get()
        local_t2p_l670_82db0306ec_3 = local_t2p_l670_82db0306ec_3._value if not local_t2p_l670_82db0306ec_3._state else local_t2p_l670_82db0306ec_3.get()
        local_t2p_l671_de96e09137_4 = local_t2p_l671_de96e09137_4._value if not local_t2p_l671_de96e09137_4._state else local_t2p_l671_de96e09137_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_68cdaa9c34, unit_2ae09099f07c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_68cdaa9c34:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_68cdaa9c34 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dispose", False, True)
        local_t2p_l672_cebd02ed0f_6 = value_6
        value_8 = local_t2p_l672_cebd02ed0f_6
        value_9 = local_t2p_l668_105b601752_1
        local_t2p_l673_c96414d41c_9 = value_9
        value_11 = local_t2p_l673_c96414d41c_9
        value_12 = "on"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l674_d1ce2788bf_14 = value_14
        value_16 = local_t2p_l673_c96414d41c_9
        value_17 = local_t2p_l674_d1ce2788bf_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l675_4094721b58_18 = value_18
        value_20 = local_t2p_l675_4094721b58_18
        value_21 = local_t2p_l673_c96414d41c_9
        value_22 = local_t2p_l674_d1ce2788bf_14
        value_23 = local_t2p_l669_b5eb9cb06d_2
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l667_78a377b956_0
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l670_82db0306ec_3
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l672_cebd02ed0f_6
        value_30 = _Cell(value_29)
        def value_31(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_148_68fae32e86(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                value_34 = capture1._value if not capture1._state else capture1.get()
                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                value_36 = _Cell(value_35)
                value_37 = capture2._value if not capture2._state else capture2.get()
                value_38 = _Cell(value_37)
                return value_31(value_33, value_36, value_38)
            return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_148_68fae32e86, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_148_68fae32e86), (state, capture0, capture1, capture2,))
        value_39 = value_31(value_26, value_28, value_30)
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", True, True, value_39, True)
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l671_de96e09137_4
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_24, value_41, value_43], 3)
        local_t2p_l676_0cbaeab165_44 = _Cell(value_44)
        value_46 = local_t2p_l676_0cbaeab165_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_47, True)
        value_49 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_49, True)
        value_51 = local_t2p_l672_cebd02ed0f_6
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
        return value_52
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_7074__386000e3d3 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_7074__386000e3d3(state, local_t2p_l680_60d4bff0cf_0, local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2, local_t2p_l683_80b808841d_3, local_t2p_l684_6b13b4dad6_4, local_t2p_l685_bed57af6b0_5, local_t2p_l686_92366ffb5a_6, local_t2p_l687_bc56bf406b_7, local_t2p_l688_493fa9e565_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_7074__386000e3d3"
    if not _by_value:
        local_t2p_l681_68a5fc9c41_1 = local_t2p_l681_68a5fc9c41_1._value if not local_t2p_l681_68a5fc9c41_1._state else local_t2p_l681_68a5fc9c41_1.get()
        local_t2p_l682_ba80ab6d2f_2 = local_t2p_l682_ba80ab6d2f_2._value if not local_t2p_l682_ba80ab6d2f_2._state else local_t2p_l682_ba80ab6d2f_2.get()
        local_t2p_l686_92366ffb5a_6 = local_t2p_l686_92366ffb5a_6._value if not local_t2p_l686_92366ffb5a_6._state else local_t2p_l686_92366ffb5a_6.get()
        local_t2p_l687_bc56bf406b_7 = local_t2p_l687_bc56bf406b_7._value if not local_t2p_l687_bc56bf406b_7._state else local_t2p_l687_bc56bf406b_7.get()
        local_t2p_l688_493fa9e565_8 = local_t2p_l688_493fa9e565_8._value if not local_t2p_l688_493fa9e565_8._state else local_t2p_l688_493fa9e565_8.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7074__386000e3d3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7074__386000e3d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7074__386000e3d3 = True
    try:
        value_10 = local_t2p_l682_ba80ab6d2f_2
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = local_t2p_l688_493fa9e565_8
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_16 = _Vector([], 0)
            local_t2p_l689_b1b645e8d3_16 = _Cell(value_16)
            value_18 = local_t2p_l689_b1b645e8d3_16
            value_19 = value_18
            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_19, "next", True, True)
            value_13 = value_20
        else:
            value_21 = local_t2p_l681_68a5fc9c41_1
            local_t2p_l690_e5fb00f723_21 = value_21
            value_23 = local_t2p_l690_e5fb00f723_21
            value_24 = "call"
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
            local_t2p_l691_23161ab220_26 = value_26
            value_28 = local_t2p_l690_e5fb00f723_21
            value_29 = local_t2p_l691_23161ab220_26
            value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
            local_t2p_l692_134db50d7d_30 = value_30
            value_32 = local_t2p_l692_134db50d7d_30
            value_33 = local_t2p_l690_e5fb00f723_21
            value_34 = local_t2p_l691_23161ab220_26
            value_35 = local_t2p_l686_92366ffb5a_6
            value_36 = _Cell(value_35)
            value_37 = local_t2p_l687_bc56bf406b_7
            value_38 = _Cell(value_37)
            value_39 = local_t2p_l688_493fa9e565_8
            value_40 = _Cell(value_39)
            value_41 = _Vector([value_36, value_38, value_40], 3)
            local_t2p_l693_291882e2f9_41 = _Cell(value_41)
            value_43 = local_t2p_l693_291882e2f9_41
            value_44 = value_43
            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_44, True)
            value_46 = value_45
            value_13 = value_46
        return value_13
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_7500__b31b0af484 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_7500__b31b0af484(state, local_t2p_l762_958dc011ef_0, local_t2p_l763_8a8c0ae1d2_1, local_t2p_l764_cc48d4c60a_2, local_t2p_l765_375e29e749_3, local_t2p_l766_b9767ceb6a_4, local_t2p_l767_4e0b331f2b_5, local_t2p_l768_78a200b398_6, local_t2p_l769_9461ad846f_7, local_t2p_l770_844ab64cac_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_7500__b31b0af484"
    if not _by_value:
        local_t2p_l763_8a8c0ae1d2_1 = local_t2p_l763_8a8c0ae1d2_1._value if not local_t2p_l763_8a8c0ae1d2_1._state else local_t2p_l763_8a8c0ae1d2_1.get()
        local_t2p_l764_cc48d4c60a_2 = local_t2p_l764_cc48d4c60a_2._value if not local_t2p_l764_cc48d4c60a_2._state else local_t2p_l764_cc48d4c60a_2.get()
        local_t2p_l765_375e29e749_3 = local_t2p_l765_375e29e749_3._value if not local_t2p_l765_375e29e749_3._state else local_t2p_l765_375e29e749_3.get()
        local_t2p_l766_b9767ceb6a_4 = local_t2p_l766_b9767ceb6a_4._value if not local_t2p_l766_b9767ceb6a_4._state else local_t2p_l766_b9767ceb6a_4.get()
        local_t2p_l767_4e0b331f2b_5 = local_t2p_l767_4e0b331f2b_5._value if not local_t2p_l767_4e0b331f2b_5._state else local_t2p_l767_4e0b331f2b_5.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7500__b31b0af484, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7500__b31b0af484:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7500__b31b0af484 = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cb", False, True)
        local_t2p_l771_ef86241590_10 = value_10
        value_12 = local_t2p_l771_ef86241590_10
        value_13 = local_t2p_l766_b9767ceb6a_4
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        local_t2p_l772_01e028b4d2_14 = value_14
        value_16 = local_t2p_l772_01e028b4d2_14
        value_17 = "shift"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
        local_t2p_l773_25a2d54c13_19 = value_19
        value_21 = local_t2p_l772_01e028b4d2_14
        value_22 = local_t2p_l773_25a2d54c13_19
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
        local_t2p_l774_f1bfee5ad1_23 = value_23
        value_25 = local_t2p_l774_f1bfee5ad1_23
        value_26 = local_t2p_l772_01e028b4d2_14
        value_27 = local_t2p_l773_25a2d54c13_19
        value_28 = _Vector([], 0)
        local_t2p_l775_706758f197_28 = _Cell(value_28)
        value_30 = local_t2p_l775_706758f197_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_31, True)
        value_33 = value_32
        local_t2p_l776_8a3d472d54_33 = value_33
        value_35 = local_t2p_l776_8a3d472d54_33
        value_36 = value_35.tag
        value_37 = value_36 == 0
        value_38 = value_37
        if not value_37:
            value_39 = local_t2p_l776_8a3d472d54_33
            value_40 = value_39.tag
            value_41 = value_40 == 1
            value_38 = value_41
        if value_38:
            value_43 = local_t2p_l765_375e29e749_3
            value_42 = value_43
        else:
            value_44 = local_t2p_l776_8a3d472d54_33
            value_42 = value_44
        value_45 = value_42
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_45, True)
        value_47 = local_t2p_l771_ef86241590_10
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        local_t2p_l777_73013fae5a_48 = value_48
        value_50 = local_t2p_l777_73013fae5a_48
        value_51 = "call"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l778_53aa33fb10_53 = value_53
        value_55 = local_t2p_l777_73013fae5a_48
        value_56 = local_t2p_l778_53aa33fb10_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l779_c8c1da2317_57 = value_57
        value_59 = local_t2p_l779_c8c1da2317_57
        value_60 = local_t2p_l777_73013fae5a_48
        value_61 = local_t2p_l778_53aa33fb10_53
        value_62 = local_t2p_l763_8a8c0ae1d2_1
        value_63 = _Cell(value_62)
        value_64 = local_t2p_l764_cc48d4c60a_2
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l767_4e0b331f2b_5
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_63, value_65, value_68], 3)
        local_t2p_l780_fbfd6948bc_69 = _Cell(value_69)
        value_71 = local_t2p_l780_fbfd6948bc_69
        value_72 = value_71
        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_72, True)
        value_74 = value_73
        return value_74
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_75
        return None
    except _Return as returned:
        return returned.value
