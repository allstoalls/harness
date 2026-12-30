# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0f85c997a7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0f85c997a7(state, local_t2p_l33969_9cca440df2_0, local_t2p_l33970_b547711741_1, local_t2p_l33971_6f25c3caf8_2, local_t2p_l33972_95eeea172c_3, local_t2p_l33973_4dbe6c218e_4, local_t2p_l33974_231b13cbd4_5, local_t2p_l33975_1c88eab371_6, local_t2p_l33976_ddc20f84bb_7, local_t2p_l33977_3fe62f03ad_8, local_t2p_l33978_8f6cf11313_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0f85c997a7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0f85c997a7, unit_6e84211e0868, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0f85c997a7:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0f85c997a7 = True
    with state._heap.frame(state, (local_t2p_l33969_9cca440df2_0, local_t2p_l33970_b547711741_1, local_t2p_l33971_6f25c3caf8_2, local_t2p_l33972_95eeea172c_3, local_t2p_l33973_4dbe6c218e_4, local_t2p_l33974_231b13cbd4_5, local_t2p_l33975_1c88eab371_6, local_t2p_l33976_ddc20f84bb_7, local_t2p_l33977_3fe62f03ad_8, local_t2p_l33978_8f6cf11313_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33978_8f6cf11313_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l33978_8f6cf11313_9.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("result_4180")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("ok")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_12, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l33978_8f6cf11313_9.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l33969_9cca440df2_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l33970_b547711741_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l33971_6f25c3caf8_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l33972_95eeea172c_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l33973_4dbe6c218e_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l33974_231b13cbd4_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l33975_1c88eab371_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l33976_ddc20f84bb_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l33977_3fe62f03ad_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__f2953ee699(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_722c8d56560652(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture4.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture5.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture6.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture7.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture8.get()
                        value_62 = _Cell(value_61)
                        return value_43(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62)
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__f2953ee699, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__f2953ee699), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_63 = _roots.keep(value_43(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__759c18db98 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__759c18db98(state, local_t2p_l34154_25eecbb386_0, local_t2p_l34155_eacd7d652f_1, local_t2p_l34156_c772d4f3bd_2, local_t2p_l34157_6b6ef5b9d5_3, local_t2p_l34158_0feb2640e9_4, local_t2p_l34159_8b7066df48_5, local_t2p_l34160_3b9d355585_6, local_t2p_l34161_0f7351ee20_7, local_t2p_l34162_213edaa1f5_8, local_t2p_l34163_7cdf33a0f0_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__759c18db98"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__759c18db98, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b3fb98d5dc0, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6652cdee45c
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__759c18db98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_e as unit_5b3fb98d5dc0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__759c18db98 = True
    with state._heap.frame(state, (local_t2p_l34154_25eecbb386_0, local_t2p_l34155_eacd7d652f_1, local_t2p_l34156_c772d4f3bd_2, local_t2p_l34157_6b6ef5b9d5_3, local_t2p_l34158_0feb2640e9_4, local_t2p_l34159_8b7066df48_5, local_t2p_l34160_3b9d355585_6, local_t2p_l34161_0f7351ee20_7, local_t2p_l34162_213edaa1f5_8, local_t2p_l34163_7cdf33a0f0_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l34163_7cdf33a0f0_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = _Cell("/^[\\x21-\\x7e]+$/")
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l34164_6965f182a4_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l34164_6965f182a4_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l34164_6965f182a4_14
                                value_17 = _storage._copy_722c8d56560652(value_16, False)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = "test"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l34165_461364a7e9_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l34165_461364a7e9_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l34164_6965f182a4_14
                                value_25 = _storage._copy_722c8d56560652(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l34165_461364a7e9_22
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l34166_a7fb1a2bd9_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l34166_a7fb1a2bd9_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = local_t2p_l34166_a7fb1a2bd9_30
                            value_33 = _storage._copy_722c8d56560652(value_32, False)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l34164_6965f182a4_14
                            value_36 = _storage._copy_722c8d56560652(value_35, False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l34165_461364a7e9_22
                            value_39 = _storage._copy_722c8d56560652(value_38, False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l34163_7cdf33a0f0_9.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("value_3757")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_42, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _roots.keep(_Vector([value_45], 1))
                                    local_t2p_l34167_7520b80ca7_46 = _roots.bind(_Cell(value_46))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_48 = _roots.keep(local_t2p_l34167_7520b80ca7_46)
                                value_49 = value_48
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_37, value_40, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53)
                        value_55 = not (value_54)
                        value_56 = value_55
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l34168_5f4831e431_57 = _roots.bind(_Cell(value_57))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_59 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_59:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l34168_5f4831e431_57.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62)
                                    value_64 = not (value_63)
                                    if value_64:
                                        def value_65():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_66 = _Cell("/^[A-Z][A-Z0-9_]*=[^=]/")
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        local_t2p_l34169_e41677ba48_67 = value_67
                                                        _roots.scopes[-1].append(local_t2p_l34169_e41677ba48_67)
                                                    with _roots.heap.statement_context:
                                                        value_69 = local_t2p_l34169_e41677ba48_67
                                                        value_70 = _storage._copy_722c8d56560652(value_69, False)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = _Cell(value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = "test"
                                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_71, value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        local_t2p_l34170_b7c740e7a7_75 = value_75
                                                        _roots.scopes[-1].append(local_t2p_l34170_b7c740e7a7_75)
                                                    with _roots.heap.statement_context:
                                                        value_77 = local_t2p_l34169_e41677ba48_67
                                                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l34170_b7c740e7a7_75
                                                        value_81 = _storage._copy_722c8d56560652(value_80, False)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_79, value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        local_t2p_l34171_16cfa0e012_83 = value_83
                                                        _roots.scopes[-1].append(local_t2p_l34171_16cfa0e012_83)
                                                    value_85 = local_t2p_l34171_16cfa0e012_83
                                                    value_86 = _storage._copy_722c8d56560652(value_85, False)
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = _Cell(value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = local_t2p_l34169_e41677ba48_67
                                                    value_89 = _storage._copy_722c8d56560652(value_88, False)
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = _Cell(value_89)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = local_t2p_l34170_b7c740e7a7_75
                                                    value_92 = _storage._copy_722c8d56560652(value_91, False)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = _Cell(value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_94 = local_t2p_l34163_7cdf33a0f0_9.get()
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = _Cell(value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell("value_3757")
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_95, value_96)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = _roots.keep(_Vector([value_98], 1))
                                                            local_t2p_l34172_8ccb35929e_99 = _roots.bind(_Cell(value_99))
                                                        value_101 = _roots.keep(local_t2p_l34172_8ccb35929e_99)
                                                        value_102 = value_101
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_87, value_90, value_93, value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = value_104
                                                local_t2p_l34168_5f4831e431_57.value = _storage._store_722c8d56560652(local_t2p_l34168_5f4831e431_57.value, value_105)
                                        value_65()
                                    else:
                                        def value_106():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_106()
                                with _roots.heap.statement_context:
                                    value_107 = local_t2p_l34168_5f4831e431_57.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _storage._copy_722c8d56560652(value_107, False)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_109)
                                    value_111 = not (value_110)
                                    if value_111:
                                        def value_112():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_113 = local_t2p_l34163_7cdf33a0f0_9.get()
                                                                        _stmt_stack[-1].append(value_113)
                                                                        value_114 = _Cell(value_113)
                                                                        _stmt_stack[-1].append(value_114)
                                                                        value_115 = _Cell("value_3757")
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_114, value_115)
                                                                        _stmt_stack[-1].append(value_116)
                                                                        local_t2p_l34173_228c7ae98f_116 = value_116
                                                                        _roots.scopes[-1].append(local_t2p_l34173_228c7ae98f_116)
                                                                    with _roots.heap.statement_context:
                                                                        value_118 = local_t2p_l34173_228c7ae98f_116
                                                                        value_119 = _storage._copy_722c8d56560652(value_118, False)
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = _Cell(value_119)
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = "startsWith"
                                                                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                                                                        _stmt_stack[-1].append(value_122)
                                                                        value_123 = _Cell(value_122)
                                                                        _stmt_stack[-1].append(value_123)
                                                                        value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_120, value_123)
                                                                        _stmt_stack[-1].append(value_124)
                                                                        local_t2p_l34174_8218591b8b_124 = value_124
                                                                        _roots.scopes[-1].append(local_t2p_l34174_8218591b8b_124)
                                                                    with _roots.heap.statement_context:
                                                                        value_126 = local_t2p_l34173_228c7ae98f_116
                                                                        value_127 = _storage._copy_722c8d56560652(value_126, False)
                                                                        _stmt_stack[-1].append(value_127)
                                                                        value_128 = _Cell(value_127)
                                                                        _stmt_stack[-1].append(value_128)
                                                                        value_129 = local_t2p_l34174_8218591b8b_124
                                                                        value_130 = _storage._copy_722c8d56560652(value_129, False)
                                                                        _stmt_stack[-1].append(value_130)
                                                                        value_131 = _Cell(value_130)
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_128, value_131)
                                                                        _stmt_stack[-1].append(value_132)
                                                                        local_t2p_l34175_ac7619a4ba_132 = value_132
                                                                        _roots.scopes[-1].append(local_t2p_l34175_ac7619a4ba_132)
                                                                    value_134 = local_t2p_l34175_ac7619a4ba_132
                                                                    value_135 = _storage._copy_722c8d56560652(value_134, False)
                                                                    _stmt_stack[-1].append(value_135)
                                                                    value_136 = _Cell(value_135)
                                                                    _stmt_stack[-1].append(value_136)
                                                                    value_137 = local_t2p_l34173_228c7ae98f_116
                                                                    value_138 = _storage._copy_722c8d56560652(value_137, False)
                                                                    _stmt_stack[-1].append(value_138)
                                                                    value_139 = _Cell(value_138)
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = local_t2p_l34174_8218591b8b_124
                                                                    value_141 = _storage._copy_722c8d56560652(value_140, False)
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = _Cell(value_141)
                                                                    _stmt_stack[-1].append(value_142)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_143 = "\""
                                                                            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                                                            value_145 = _Cell(value_144)
                                                                            value_146 = _Vector([value_145], 1)
                                                                            local_t2p_l34176_fb1c53fe4b_146 = _roots.bind(_Cell(value_146))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_148 = _roots.keep(local_t2p_l34176_fb1c53fe4b_146)
                                                                        value_149 = value_148
                                                                    value_150 = _Cell(value_149)
                                                                    _stmt_stack[-1].append(value_150)
                                                                    value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_136, value_139, value_142, value_150)
                                                                    _stmt_stack[-1].append(value_151)
                                                                    value_152 = value_151
                                                                local_t2p_l34177_373c15e759_152 = _roots.bind(_Cell(value_152))
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_154 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_154:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_155 = local_t2p_l34177_373c15e759_152.get()
                                                                            _stmt_stack[-1].append(value_155)
                                                                            value_156 = _storage._copy_722c8d56560652(value_155, False)
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = _Cell(value_156)
                                                                            _stmt_stack[-1].append(value_157)
                                                                            value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_157)
                                                                            value_159 = not (value_158)
                                                                            if value_159:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_160():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_161 = local_t2p_l34163_7cdf33a0f0_9.get()
                                                                                                _stmt_stack[-1].append(value_161)
                                                                                                value_162 = _Cell(value_161)
                                                                                                _stmt_stack[-1].append(value_162)
                                                                                                value_163 = _Cell("value_3757")
                                                                                                _stmt_stack[-1].append(value_163)
                                                                                                value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_162, value_163)
                                                                                                _stmt_stack[-1].append(value_164)
                                                                                                local_t2p_l34178_dda2ba7ea4_164 = value_164
                                                                                                _roots.scopes[-1].append(local_t2p_l34178_dda2ba7ea4_164)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_166 = local_t2p_l34178_dda2ba7ea4_164
                                                                                                value_167 = _storage._copy_722c8d56560652(value_166, False)
                                                                                                _stmt_stack[-1].append(value_167)
                                                                                                value_168 = _Cell(value_167)
                                                                                                _stmt_stack[-1].append(value_168)
                                                                                                value_169 = "startsWith"
                                                                                                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                                                                                                _stmt_stack[-1].append(value_170)
                                                                                                value_171 = _Cell(value_170)
                                                                                                _stmt_stack[-1].append(value_171)
                                                                                                value_172 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_168, value_171)
                                                                                                _stmt_stack[-1].append(value_172)
                                                                                                local_t2p_l34179_8e29ac13d4_172 = value_172
                                                                                                _roots.scopes[-1].append(local_t2p_l34179_8e29ac13d4_172)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_174 = local_t2p_l34178_dda2ba7ea4_164
                                                                                                value_175 = _storage._copy_722c8d56560652(value_174, False)
                                                                                                _stmt_stack[-1].append(value_175)
                                                                                                value_176 = _Cell(value_175)
                                                                                                _stmt_stack[-1].append(value_176)
                                                                                                value_177 = local_t2p_l34179_8e29ac13d4_172
                                                                                                value_178 = _storage._copy_722c8d56560652(value_177, False)
                                                                                                _stmt_stack[-1].append(value_178)
                                                                                                value_179 = _Cell(value_178)
                                                                                                _stmt_stack[-1].append(value_179)
                                                                                                value_180 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_176, value_179)
                                                                                                _stmt_stack[-1].append(value_180)
                                                                                                local_t2p_l34180_bf8f403531_180 = value_180
                                                                                                _roots.scopes[-1].append(local_t2p_l34180_bf8f403531_180)
                                                                                            value_182 = local_t2p_l34180_bf8f403531_180
                                                                                            value_183 = _storage._copy_722c8d56560652(value_182, False)
                                                                                            _stmt_stack[-1].append(value_183)
                                                                                            value_184 = _Cell(value_183)
                                                                                            _stmt_stack[-1].append(value_184)
                                                                                            value_185 = local_t2p_l34178_dda2ba7ea4_164
                                                                                            value_186 = _storage._copy_722c8d56560652(value_185, False)
                                                                                            _stmt_stack[-1].append(value_186)
                                                                                            value_187 = _Cell(value_186)
                                                                                            _stmt_stack[-1].append(value_187)
                                                                                            value_188 = local_t2p_l34179_8e29ac13d4_172
                                                                                            value_189 = _storage._copy_722c8d56560652(value_188, False)
                                                                                            _stmt_stack[-1].append(value_189)
                                                                                            value_190 = _Cell(value_189)
                                                                                            _stmt_stack[-1].append(value_190)
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_191 = "'"
                                                                                                    value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                                                                                                    value_193 = _Cell(value_192)
                                                                                                    value_194 = _Vector([value_193], 1)
                                                                                                    local_t2p_l34181_3b6ee059b8_194 = _roots.bind(_Cell(value_194))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_196 = _roots.keep(local_t2p_l34181_3b6ee059b8_194)
                                                                                                value_197 = value_196
                                                                                            value_198 = _Cell(value_197)
                                                                                            _stmt_stack[-1].append(value_198)
                                                                                            value_199 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_184, value_187, value_190, value_198)
                                                                                            _stmt_stack[-1].append(value_199)
                                                                                            value_200 = value_199
                                                                                        return value_200
                                                                                    value_201 = _roots.keep(value_160())
                                                                                    local_t2p_l34177_373c15e759_152.value = _storage._store_722c8d56560652(local_t2p_l34177_373c15e759_152.value, value_201)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            value_202 = local_t2p_l34177_373c15e759_152.get()
                                                                            _stmt_stack[-1].append(value_202)
                                                                            value_203 = _storage._copy_722c8d56560652(value_202, False)
                                                                            _stmt_stack[-1].append(value_203)
                                                                            value_204 = _Cell(value_203)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_204)
                                                                            value_206 = not (value_205)
                                                                            if value_206:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_207():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_208 = local_t2p_l34163_7cdf33a0f0_9.get()
                                                                                                _stmt_stack[-1].append(value_208)
                                                                                                value_209 = _Cell(value_208)
                                                                                                _stmt_stack[-1].append(value_209)
                                                                                                value_210 = _Cell("value_3757")
                                                                                                _stmt_stack[-1].append(value_210)
                                                                                                value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_209, value_210)
                                                                                                _stmt_stack[-1].append(value_211)
                                                                                                local_t2p_l34182_4dcb6f415c_211 = value_211
                                                                                                _roots.scopes[-1].append(local_t2p_l34182_4dcb6f415c_211)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_213 = local_t2p_l34182_4dcb6f415c_211
                                                                                                value_214 = _storage._copy_722c8d56560652(value_213, False)
                                                                                                _stmt_stack[-1].append(value_214)
                                                                                                value_215 = _Cell(value_214)
                                                                                                _stmt_stack[-1].append(value_215)
                                                                                                value_216 = "charCodeAt"
                                                                                                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                                                                                                _stmt_stack[-1].append(value_217)
                                                                                                value_218 = _Cell(value_217)
                                                                                                _stmt_stack[-1].append(value_218)
                                                                                                value_219 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_215, value_218)
                                                                                                _stmt_stack[-1].append(value_219)
                                                                                                local_t2p_l34183_db01286415_219 = value_219
                                                                                                _roots.scopes[-1].append(local_t2p_l34183_db01286415_219)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_221 = local_t2p_l34182_4dcb6f415c_211
                                                                                                value_222 = _storage._copy_722c8d56560652(value_221, False)
                                                                                                _stmt_stack[-1].append(value_222)
                                                                                                value_223 = _Cell(value_222)
                                                                                                _stmt_stack[-1].append(value_223)
                                                                                                value_224 = local_t2p_l34183_db01286415_219
                                                                                                value_225 = _storage._copy_722c8d56560652(value_224, False)
                                                                                                _stmt_stack[-1].append(value_225)
                                                                                                value_226 = _Cell(value_225)
                                                                                                _stmt_stack[-1].append(value_226)
                                                                                                value_227 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_223, value_226)
                                                                                                _stmt_stack[-1].append(value_227)
                                                                                                local_t2p_l34184_3b0a4e9dc6_227 = value_227
                                                                                                _roots.scopes[-1].append(local_t2p_l34184_3b0a4e9dc6_227)
                                                                                            value_229 = local_t2p_l34184_3b0a4e9dc6_227
                                                                                            value_230 = _storage._copy_722c8d56560652(value_229, False)
                                                                                            _stmt_stack[-1].append(value_230)
                                                                                            value_231 = _Cell(value_230)
                                                                                            _stmt_stack[-1].append(value_231)
                                                                                            value_232 = local_t2p_l34182_4dcb6f415c_211
                                                                                            value_233 = _storage._copy_722c8d56560652(value_232, False)
                                                                                            _stmt_stack[-1].append(value_233)
                                                                                            value_234 = _Cell(value_233)
                                                                                            _stmt_stack[-1].append(value_234)
                                                                                            value_235 = local_t2p_l34183_db01286415_219
                                                                                            value_236 = _storage._copy_722c8d56560652(value_235, False)
                                                                                            _stmt_stack[-1].append(value_236)
                                                                                            value_237 = _Cell(value_236)
                                                                                            _stmt_stack[-1].append(value_237)
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_238 = 0.0
                                                                                                    value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_238,))
                                                                                                    value_240 = _Cell(value_239)
                                                                                                    value_241 = _Vector([value_240], 1)
                                                                                                    local_t2p_l34185_1962032ae5_241 = _roots.bind(_Cell(value_241))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_243 = _roots.keep(local_t2p_l34185_1962032ae5_241)
                                                                                                value_244 = value_243
                                                                                            value_245 = _Cell(value_244)
                                                                                            _stmt_stack[-1].append(value_245)
                                                                                            value_246 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_231, value_234, value_237, value_245)
                                                                                            _stmt_stack[-1].append(value_246)
                                                                                            value_247 = value_246
                                                                                        return value_247
                                                                                    value_248 = _roots.keep(value_207())
                                                                                    value_249 = _Cell(value_248)
                                                                                    _stmt_stack[-1].append(value_249)
                                                                                    value_250 = 96.0
                                                                                    value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_250,))
                                                                                    _stmt_stack[-1].append(value_251)
                                                                                    value_252 = _Cell(value_251)
                                                                                    _stmt_stack[-1].append(value_252)
                                                                                    value_253 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_249, value_252)
                                                                                    value_254 = value_253
                                                                                    value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_254,))
                                                                                    _stmt_stack[-1].append(value_255)
                                                                                    local_t2p_l34177_373c15e759_152.value = _storage._store_722c8d56560652(local_t2p_l34177_373c15e759_152.value, value_255)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        pass
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                            value_256 = local_t2p_l34177_373c15e759_152.get()
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = _storage._copy_722c8d56560652(value_256, False)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = value_257
                                                        local_t2p_l34186_dfdef1b684_258 = value_258
                                                        _roots.scopes[-1].append(local_t2p_l34186_dfdef1b684_258)
                                                    value_260 = local_t2p_l34186_dfdef1b684_258
                                                    value_261 = _storage._copy_722c8d56560652(value_260, False)
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = _Cell(value_261)
                                                    _stmt_stack[-1].append(value_262)
                                                    value_263 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_262)
                                                    if value_263:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_265 = local_t2p_l34163_7cdf33a0f0_9.get()
                                                                _stmt_stack[-1].append(value_265)
                                                                value_266 = _Cell(value_265)
                                                                _stmt_stack[-1].append(value_266)
                                                                value_267 = _Cell("value_3757")
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_266, value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                local_t2p_l34187_2c734bd93f_268 = value_268
                                                                _roots.scopes[-1].append(local_t2p_l34187_2c734bd93f_268)
                                                            with _roots.heap.statement_context:
                                                                value_270 = local_t2p_l34187_2c734bd93f_268
                                                                value_271 = _storage._copy_722c8d56560652(value_270, False)
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = _Cell(value_271)
                                                                _stmt_stack[-1].append(value_272)
                                                                value_273 = "at"
                                                                value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_273,))
                                                                _stmt_stack[-1].append(value_274)
                                                                value_275 = _Cell(value_274)
                                                                _stmt_stack[-1].append(value_275)
                                                                value_276 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_272, value_275)
                                                                _stmt_stack[-1].append(value_276)
                                                                local_t2p_l34188_556448d778_276 = value_276
                                                                _roots.scopes[-1].append(local_t2p_l34188_556448d778_276)
                                                            with _roots.heap.statement_context:
                                                                value_278 = local_t2p_l34187_2c734bd93f_268
                                                                value_279 = _storage._copy_722c8d56560652(value_278, False)
                                                                _stmt_stack[-1].append(value_279)
                                                                value_280 = _Cell(value_279)
                                                                _stmt_stack[-1].append(value_280)
                                                                value_281 = local_t2p_l34188_556448d778_276
                                                                value_282 = _storage._copy_722c8d56560652(value_281, False)
                                                                _stmt_stack[-1].append(value_282)
                                                                value_283 = _Cell(value_282)
                                                                _stmt_stack[-1].append(value_283)
                                                                value_284 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_280, value_283)
                                                                _stmt_stack[-1].append(value_284)
                                                                local_t2p_l34189_75fa4e95ff_284 = value_284
                                                                _roots.scopes[-1].append(local_t2p_l34189_75fa4e95ff_284)
                                                            value_286 = local_t2p_l34189_75fa4e95ff_284
                                                            value_287 = _storage._copy_722c8d56560652(value_286, False)
                                                            _stmt_stack[-1].append(value_287)
                                                            value_288 = _Cell(value_287)
                                                            _stmt_stack[-1].append(value_288)
                                                            value_289 = local_t2p_l34187_2c734bd93f_268
                                                            value_290 = _storage._copy_722c8d56560652(value_289, False)
                                                            _stmt_stack[-1].append(value_290)
                                                            value_291 = _Cell(value_290)
                                                            _stmt_stack[-1].append(value_291)
                                                            value_292 = local_t2p_l34188_556448d778_276
                                                            value_293 = _storage._copy_722c8d56560652(value_292, False)
                                                            _stmt_stack[-1].append(value_293)
                                                            value_294 = _Cell(value_293)
                                                            _stmt_stack[-1].append(value_294)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_295 = 1.0
                                                                    value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_295,))
                                                                    _stmt_stack[-1].append(value_296)
                                                                    value_297 = _Cell(value_296)
                                                                    _stmt_stack[-1].append(value_297)
                                                                    value_298 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_297)
                                                                    _stmt_stack[-1].append(value_298)
                                                                    value_299 = _Cell(value_298)
                                                                    _stmt_stack[-1].append(value_299)
                                                                    value_300 = _roots.keep(_Vector([value_299], 1))
                                                                    local_t2p_l34190_1d07018f1a_300 = _roots.bind(_Cell(value_300))
                                                                value_302 = _roots.keep(local_t2p_l34190_1d07018f1a_300)
                                                                value_303 = value_302
                                                            value_304 = _Cell(value_303)
                                                            _stmt_stack[-1].append(value_304)
                                                            value_305 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_288, value_291, value_294, value_304)
                                                            _stmt_stack[-1].append(value_305)
                                                            value_306 = value_305
                                                        value_307 = _Cell(value_306)
                                                        _stmt_stack[-1].append(value_307)
                                                        value_308 = local_t2p_l34163_7cdf33a0f0_9.get()
                                                        _stmt_stack[-1].append(value_308)
                                                        value_309 = _Cell(value_308)
                                                        _stmt_stack[-1].append(value_309)
                                                        value_310 = _Cell("value_3757")
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_309, value_310)
                                                        _stmt_stack[-1].append(value_311)
                                                        value_312 = _Cell(value_311)
                                                        _stmt_stack[-1].append(value_312)
                                                        value_313 = 0.0
                                                        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_313,))
                                                        _stmt_stack[-1].append(value_314)
                                                        value_315 = _Cell(value_314)
                                                        _stmt_stack[-1].append(value_315)
                                                        value_316 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_312, value_315)
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = _Cell(value_316)
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_307, value_317)
                                                        value_319 = value_318
                                                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_319,))
                                                        _stmt_stack[-1].append(value_320)
                                                        value_264 = value_320
                                                    else:
                                                        value_321 = local_t2p_l34186_dfdef1b684_258
                                                        value_322 = _storage._copy_722c8d56560652(value_321, False)
                                                        _stmt_stack[-1].append(value_322)
                                                        value_264 = value_322
                                                    value_323 = _roots.keep(value_264)
                                                local_t2p_l34168_5f4831e431_57.value = _storage._store_722c8d56560652(local_t2p_l34168_5f4831e431_57.value, value_323)
                                        value_112()
                                    else:
                                        def value_324():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_324()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_325 = local_t2p_l34168_5f4831e431_57.get()
                    _stmt_stack[-1].append(value_325)
                    value_326 = _storage._copy_722c8d56560652(value_325, False)
                    _stmt_stack[-1].append(value_326)
                    value_327 = value_326
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_12, value_328)
            _stmt_stack.append([])
            try:
                value_330 = local_t2p_l34163_7cdf33a0f0_9.get()
                _stmt_stack[-1].append(value_330)
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = local_t2p_l34154_25eecbb386_0.get()
                _stmt_stack[-1].append(value_332)
                value_333 = _storage._copy_722c8d56560652(value_332, False)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = local_t2p_l34155_eacd7d652f_1.get()
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = local_t2p_l34156_c772d4f3bd_2.get()
                _stmt_stack[-1].append(value_337)
                value_338 = _Cell(value_337)
                _stmt_stack[-1].append(value_338)
                value_339 = local_t2p_l34157_6b6ef5b9d5_3.get()
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = local_t2p_l34158_0feb2640e9_4.get()
                _stmt_stack[-1].append(value_341)
                value_342 = _Cell(value_341)
                _stmt_stack[-1].append(value_342)
                value_343 = local_t2p_l34159_8b7066df48_5.get()
                _stmt_stack[-1].append(value_343)
                value_344 = _Cell(value_343)
                _stmt_stack[-1].append(value_344)
                value_345 = local_t2p_l34160_3b9d355585_6.get()
                _stmt_stack[-1].append(value_345)
                value_346 = _Cell(value_345)
                _stmt_stack[-1].append(value_346)
                value_347 = local_t2p_l34161_0f7351ee20_7.get()
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell(value_347)
                _stmt_stack[-1].append(value_348)
                value_349 = local_t2p_l34162_213edaa1f5_8.get()
                _stmt_stack[-1].append(value_349)
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                def value_351(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__cb4711546d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_352 = capture0.get()
                        value_353 = _storage._copy_722c8d56560652(value_352, True)
                        value_354 = _Cell(value_353)
                        value_355 = capture1.get()
                        value_356 = _Cell(value_355)
                        value_357 = capture2.get()
                        value_358 = _Cell(value_357)
                        value_359 = capture3.get()
                        value_360 = _Cell(value_359)
                        value_361 = capture4.get()
                        value_362 = _Cell(value_361)
                        value_363 = capture5.get()
                        value_364 = _Cell(value_363)
                        value_365 = capture6.get()
                        value_366 = _Cell(value_365)
                        value_367 = capture7.get()
                        value_368 = _Cell(value_367)
                        value_369 = capture8.get()
                        value_370 = _Cell(value_369)
                        return value_351(value_354, value_356, value_358, value_360, value_362, value_364, value_366, value_368, value_370)
                    return _Function(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__cb4711546d, invoke, clone, state._function_code(unit_5b3fb98d5dc0.fn_apps_desktop_src_client_WelcomePage_tsx__cb4711546d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_371 = _roots.keep(value_351(value_334, value_336, value_338, value_340, value_342, value_344, value_346, value_348, value_350))
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_331, value_372)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__2ca7eaf877 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__2ca7eaf877(state, local_t2p_l34230_8371b0f51d_0, local_t2p_l34231_3459212a9b_1, local_t2p_l34232_0ab7fc45ab_2, local_t2p_l34233_72d338b14f_3, local_t2p_l34234_12e1347798_4, local_t2p_l34235_c54fcf7667_5, local_t2p_l34236_e411a0cb39_6, local_t2p_l34237_827ec21cb3_7, local_t2p_l34238_b7ac1bf88e_8, local_t2p_l34239_7ad9fcc0c8_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2ca7eaf877"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2ca7eaf877, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2ca7eaf877:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2ca7eaf877 = True
    with state._heap.frame(state, (local_t2p_l34230_8371b0f51d_0, local_t2p_l34231_3459212a9b_1, local_t2p_l34232_0ab7fc45ab_2, local_t2p_l34233_72d338b14f_3, local_t2p_l34234_12e1347798_4, local_t2p_l34235_c54fcf7667_5, local_t2p_l34236_e411a0cb39_6, local_t2p_l34237_827ec21cb3_7, local_t2p_l34238_b7ac1bf88e_8, local_t2p_l34239_7ad9fcc0c8_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34239_7ad9fcc0c8_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__7733d72fbf = False
def fn_apps_desktop_src_client_WelcomePage_tsx__7733d72fbf(state, local_t2p_l34394_fa9f03fe62_0, local_t2p_l34395_313e507fd0_1, local_t2p_l34396_dfb9eff05c_2, local_t2p_l34397_54f296d36f_3, local_t2p_l34398_52fb97ea9e_4, local_t2p_l34399_b360bac049_5, local_t2p_l34400_14ed05c7c9_6, local_t2p_l34401_619c1dabea_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__7733d72fbf"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7733d72fbf, unit_6e84211e0868, unit_a28d0c353178, unit_a3f5c78ce292, unit_d24b0268cb07
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7733d72fbf:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7733d72fbf = True
    with state._heap.frame(state, (local_t2p_l34394_fa9f03fe62_0, local_t2p_l34395_313e507fd0_1, local_t2p_l34396_dfb9eff05c_2, local_t2p_l34397_54f296d36f_3, local_t2p_l34398_52fb97ea9e_4, local_t2p_l34399_b360bac049_5, local_t2p_l34400_14ed05c7c9_6, local_t2p_l34401_619c1dabea_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34401_619c1dabea_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l34401_619c1dabea_7.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l34394_fa9f03fe62_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l34395_313e507fd0_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l34396_dfb9eff05c_2.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l34397_54f296d36f_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l34398_52fb97ea9e_4.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l34399_b360bac049_5.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l34400_14ed05c7c9_6.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__5bc1ba8614(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _storage._copy_722c8d56560652(value_32, True)
                                value_34 = _Cell(value_33)
                                value_35 = capture1.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture2.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture3.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture4.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture5.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture6.get()
                                value_46 = _Cell(value_45)
                                return value_31(value_34, value_36, value_38, value_40, value_42, value_44, value_46)
                            return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__5bc1ba8614, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__5bc1ba8614), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l34401_619c1dabea_7.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l34394_fa9f03fe62_0.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l34395_313e507fd0_1.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l34396_dfb9eff05c_2.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l34397_54f296d36f_3.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l34398_52fb97ea9e_4.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l34399_b360bac049_5.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l34400_14ed05c7c9_6.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_68 = capture0.get()
                                value_69 = _storage._copy_722c8d56560652(value_68, True)
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture3.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture4.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture5.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture6.get()
                                value_82 = _Cell(value_81)
                                return value_67(value_70, value_72, value_74, value_76, value_78, value_80, value_82)
                            return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__008ad2eb35), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_51, value_84)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__35d93d4124 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__35d93d4124(state, local_t2p_l34471_29ebcec40f_0, local_t2p_l34472_77d6f3a963_1, local_t2p_l34473_2bd8eec3fc_2, local_t2p_l34474_1184603fff_3, local_t2p_l34475_24267ab8d3_4, local_t2p_l34476_8b6a00d838_5, local_t2p_l34477_7ce4c02488_6, local_t2p_l34478_44ced84a9c_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__35d93d4124"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__35d93d4124, unit_17812333fffb, unit_6722b0d80339, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__35d93d4124:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__35d93d4124 = True
    with state._heap.frame(state, (local_t2p_l34471_29ebcec40f_0, local_t2p_l34472_77d6f3a963_1, local_t2p_l34473_2bd8eec3fc_2, local_t2p_l34474_1184603fff_3, local_t2p_l34475_24267ab8d3_4, local_t2p_l34476_8b6a00d838_5, local_t2p_l34477_7ce4c02488_6, local_t2p_l34478_44ced84a9c_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34478_44ced84a9c_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34471_29ebcec40f_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34472_77d6f3a963_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34473_2bd8eec3fc_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34474_1184603fff_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34475_24267ab8d3_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34476_8b6a00d838_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34477_7ce4c02488_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__06fb9bc638(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture4.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture5.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture6.get()
                        value_41 = _Cell(value_40)
                        return value_26(value_29, value_31, value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__06fb9bc638, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__06fb9bc638), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_10, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l34478_44ced84a9c_7.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l34471_29ebcec40f_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _storage._copy_722c8d56560652(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l34472_77d6f3a963_1.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l34473_2bd8eec3fc_2.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l34474_1184603fff_3.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l34475_24267ab8d3_4.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l34476_8b6a00d838_5.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l34477_7ce4c02488_6.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                def value_62(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__cfd83ea286(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_63 = capture0.get()
                        value_64 = _storage._copy_722c8d56560652(value_63, True)
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        return value_62(value_65, value_67, value_69, value_71, value_73, value_75, value_77)
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__cfd83ea286, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__cfd83ea286), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_78 = _roots.keep(value_62(value_49, value_51, value_53, value_55, value_57, value_59, value_61))
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_46, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l34478_44ced84a9c_7.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l34471_29ebcec40f_0.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _storage._copy_722c8d56560652(value_83, False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l34472_77d6f3a963_1.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l34473_2bd8eec3fc_2.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l34474_1184603fff_3.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l34475_24267ab8d3_4.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l34476_8b6a00d838_5.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l34477_7ce4c02488_6.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                def value_98(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__17ee281517(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_99 = capture0.get()
                        value_100 = _storage._copy_722c8d56560652(value_99, True)
                        value_101 = _Cell(value_100)
                        value_102 = capture1.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture2.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture3.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture4.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture5.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture6.get()
                        value_113 = _Cell(value_112)
                        return value_98(value_101, value_103, value_105, value_107, value_109, value_111, value_113)
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__17ee281517, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__17ee281517), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_114 = _roots.keep(value_98(value_85, value_87, value_89, value_91, value_93, value_95, value_97))
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_82, value_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__2e0e6b11f6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__2e0e6b11f6(state, local_t2p_l34598_38a6bdbaf6_0, local_t2p_l34599_924fbe63fa_1, local_t2p_l34600_a2c12ffe45_2, local_t2p_l34601_3fdc41d52b_3, local_t2p_l34602_40afb52e0e_4, local_t2p_l34603_eeb4fcdefd_5, local_t2p_l34604_28ec433223_6, local_t2p_l34605_4e2526a483_7, local_t2p_l34606_0b5ee8bfd6_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2e0e6b11f6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2e0e6b11f6, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2e0e6b11f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2e0e6b11f6 = True
    with state._heap.frame(state, (local_t2p_l34598_38a6bdbaf6_0, local_t2p_l34599_924fbe63fa_1, local_t2p_l34600_a2c12ffe45_2, local_t2p_l34601_3fdc41d52b_3, local_t2p_l34602_40afb52e0e_4, local_t2p_l34603_eeb4fcdefd_5, local_t2p_l34604_28ec433223_6, local_t2p_l34605_4e2526a483_7, local_t2p_l34606_0b5ee8bfd6_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34605_4e2526a483_7.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l34606_0b5ee8bfd6_8.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("state_5028")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _roots.keep(_Vector([value_20], 1))
                        local_t2p_l34607_507cafc8d8_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l34607_507cafc8d8_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("showAccount")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_15, value_25, value_26, value_27)
                _stmt_stack[-1].append(value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l34606_0b5ee8bfd6_8.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34598_38a6bdbaf6_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34599_924fbe63fa_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34600_a2c12ffe45_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l34601_3fdc41d52b_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l34602_40afb52e0e_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l34603_eeb4fcdefd_5.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l34604_28ec433223_6.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l34605_4e2526a483_7.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8a2131b73e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_722c8d56560652(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture2.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture3.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture4.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture5.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture6.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture7.get()
                        value_65 = _Cell(value_64)
                        return value_48(value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65)
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8a2131b73e, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8a2131b73e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_66 = _roots.keep(value_48(value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f(state, local_t2p_l34795_2b9233f294_0, local_t2p_l34796_e6d987f8c9_1, local_t2p_l34797_2bb1460e0a_2, local_t2p_l34798_012121de92_3, local_t2p_l34799_fab3d90f8b_4, local_t2p_l34800_40eee5665e_5, local_t2p_l34801_608a29fe8d_6, local_t2p_l34802_02989cce1b_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f, unit_6262122d0ea1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__b8333a392f = True
    with state._heap.frame(state, (local_t2p_l34795_2b9233f294_0, local_t2p_l34796_e6d987f8c9_1, local_t2p_l34797_2bb1460e0a_2, local_t2p_l34798_012121de92_3, local_t2p_l34799_fab3d90f8b_4, local_t2p_l34800_40eee5665e_5, local_t2p_l34801_608a29fe8d_6, local_t2p_l34802_02989cce1b_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34802_02989cce1b_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34795_2b9233f294_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34796_e6d987f8c9_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34797_2bb1460e0a_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34798_012121de92_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34799_fab3d90f8b_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34800_40eee5665e_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34801_608a29fe8d_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__c2d08ab69f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture4.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture5.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture6.get()
                        value_41 = _Cell(value_40)
                        return value_26(value_29, value_31, value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__c2d08ab69f, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__c2d08ab69f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(0.0)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_10, value_43, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__2257cf8831 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__2257cf8831(state, local_t2p_l34811_338e681b24_0, local_t2p_l34812_a605ae30d2_1, local_t2p_l34813_f5ffc2425f_2, local_t2p_l34814_8cd79f75a7_3, local_t2p_l34815_980bc6ea28_4, local_t2p_l34816_2107bd30f2_5, local_t2p_l34817_2990753b28_6, local_t2p_l34818_a7b5d39ecf_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__2257cf8831"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2257cf8831, unit_433b077bddaa, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2257cf8831:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__2257cf8831 = True
    with state._heap.frame(state, (local_t2p_l34811_338e681b24_0, local_t2p_l34812_a605ae30d2_1, local_t2p_l34813_f5ffc2425f_2, local_t2p_l34814_8cd79f75a7_3, local_t2p_l34815_980bc6ea28_4, local_t2p_l34816_2107bd30f2_5, local_t2p_l34817_2990753b28_6, local_t2p_l34818_a7b5d39ecf_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34814_8cd79f75a7_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = False
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l34819_597688f95e_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l34819_597688f95e_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("setCancelling")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_14, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l34818_a7b5d39ecf_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34811_338e681b24_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34812_a605ae30d2_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l34813_f5ffc2425f_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l34814_8cd79f75a7_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l34815_980bc6ea28_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34816_2107bd30f2_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34817_2990753b28_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_722c8d56560652(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture4.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture5.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture6.get()
                        value_58 = _Cell(value_57)
                        return value_43(value_46, value_48, value_50, value_52, value_54, value_56, value_58)
                    return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__01c337c5d4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_59 = _roots.keep(value_43(value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__4e3342aadb = False
def fn_apps_desktop_src_client_WelcomePage_tsx__4e3342aadb(state, local_t2p_l35047_58aebb1600_0, local_t2p_l35048_c567f81169_1, local_t2p_l35049_cdbefa5c82_2, local_t2p_l35050_1350c13e49_3, local_t2p_l35051_f204d436ba_4, local_t2p_l35052_ead12f1c99_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__4e3342aadb"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4e3342aadb, unit_47c3e1db9f26, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4e3342aadb:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4e3342aadb = True
    with state._heap.frame(state, (local_t2p_l35047_58aebb1600_0, local_t2p_l35048_c567f81169_1, local_t2p_l35049_cdbefa5c82_2, local_t2p_l35050_1350c13e49_3, local_t2p_l35051_f204d436ba_4, local_t2p_l35052_ead12f1c99_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35052_ead12f1c99_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l35051_f204d436ba_4.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("current")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l35053_c8b6522c7d_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l35053_c8b6522c7d_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = local_t2p_l35053_c8b6522c7d_14
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l35048_c567f81169_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("current")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l35052_ead12f1c99_5.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("current_5818")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_27, value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_20 = value_35
                    else:
                        value_36 = local_t2p_l35053_c8b6522c7d_14
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_20 = value_37
                    value_38 = _roots.keep(value_20)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l35052_ead12f1c99_5.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l35047_58aebb1600_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l35048_c567f81169_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l35049_cdbefa5c82_2.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l35050_1350c13e49_3.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l35051_f204d436ba_4.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                def value_54(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__66667aebcc(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_55 = capture0.get()
                        value_56 = _storage._copy_722c8d56560652(value_55, True)
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture4.get()
                        value_65 = _Cell(value_64)
                        return value_54(value_57, value_59, value_61, value_63, value_65)
                    return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__66667aebcc, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__66667aebcc), (state, capture0, capture1, capture2, capture3, capture4,))
                value_66 = _roots.keep(value_54(value_45, value_47, value_49, value_51, value_53))
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f8119e17e0 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f8119e17e0(state, local_t2p_l35129_8fc2b756d2_0, local_t2p_l35130_071ba4a19c_1, local_t2p_l35131_bcaf3ab2e2_2, local_t2p_l35132_09195a0895_3, local_t2p_l35133_07269d7ca8_4, local_t2p_l35134_69327f354a_5, local_t2p_l35135_ad34f4751d_6):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f8119e17e0"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f8119e17e0, unit_87b3dfcaf4a2, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f8119e17e0:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f8119e17e0 = True
    with state._heap.frame(state, (local_t2p_l35129_8fc2b756d2_0, local_t2p_l35130_071ba4a19c_1, local_t2p_l35131_bcaf3ab2e2_2, local_t2p_l35132_09195a0895_3, local_t2p_l35133_07269d7ca8_4, local_t2p_l35134_69327f354a_5, local_t2p_l35135_ad34f4751d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l35134_69327f354a_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l35135_ad34f4751d_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l35136_7bc528ffc5_13 = value_13
                _roots.scopes[-1].append(local_t2p_l35136_7bc528ffc5_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l35136_7bc528ffc5_13
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l35129_8fc2b756d2_0.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l35130_071ba4a19c_1.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l35131_bcaf3ab2e2_2.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l35132_09195a0895_3.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l35133_07269d7ca8_4.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            def value_30(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5):
                                    return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__421b70d4ba(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                                def clone():
                                    value_31 = capture0.get()
                                    value_32 = _storage._copy_722c8d56560652(value_31, True)
                                    value_33 = _Cell(value_32)
                                    value_34 = capture1.get()
                                    value_35 = _Cell(value_34)
                                    value_36 = capture2.get()
                                    value_37 = _Cell(value_36)
                                    value_38 = capture3.get()
                                    value_39 = _Cell(value_38)
                                    value_40 = capture4.get()
                                    value_41 = _Cell(value_40)
                                    return value_30(value_33, value_35, value_37, value_39, value_41)
                                return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__421b70d4ba, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__421b70d4ba), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_42 = _roots.keep(value_30(value_21, value_23, value_25, value_27, value_29))
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_18, value_43)
                            _stmt_stack[-1].append(value_44)
                            raise _Return(value_44)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_16:
                        if value_16.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l35137_c6aaa00c5f_44 = _roots.bind(_Cell(value_16.value))
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l35136_7bc528ffc5_13
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l35137_c6aaa00c5f_44.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _storage._copy_722c8d56560652(value_48, False)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_47, value_50)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l35136_7bc528ffc5_13
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    raise _Return(value_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            raise
                except BaseException as value_16:
                    value_15 = value_16
                if not isinstance(value_15, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_15):
                            pass
                    except BaseException as value_16:
                        value_15 = value_16
                if value_15 is not None:
                    raise value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__120b660c6d = False
def fn_apps_desktop_src_client_WelcomePage_tsx__120b660c6d(state, local_t2p_l35220_3ce1ef0d69_0, local_t2p_l35221_3378c641a3_1, local_t2p_l35222_834a7ea0ce_2, local_t2p_l35223_37ac068045_3, local_t2p_l35224_ed9d994fc8_4, local_t2p_l35225_f5ab5e186a_5, local_t2p_l35226_efc550c9d9_6, local_t2p_l35227_7b21fb870a_7, local_t2p_l35228_cc72229a7a_8):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__120b660c6d"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__120b660c6d, unit_17812333fffb, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bb8e3355b0d6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__120b660c6d:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__120b660c6d = True
    with state._heap.frame(state, (local_t2p_l35220_3ce1ef0d69_0, local_t2p_l35221_3378c641a3_1, local_t2p_l35222_834a7ea0ce_2, local_t2p_l35223_37ac068045_3, local_t2p_l35224_ed9d994fc8_4, local_t2p_l35225_f5ab5e186a_5, local_t2p_l35226_efc550c9d9_6, local_t2p_l35227_7b21fb870a_7, local_t2p_l35228_cc72229a7a_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("takeNotice")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l35229_1bf0d1eb21_12 = value_12
                _roots.scopes[-1].append(local_t2p_l35229_1bf0d1eb21_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("stop")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l35230_b5b96a9b99_16 = value_16
                _roots.scopes[-1].append(local_t2p_l35230_b5b96a9b99_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l35223_37ac068045_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l35231_75c66d4c5f_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l35231_75c66d4c5f_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_22 = "current"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        local_t2p_l35232_73f0fb5008_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l35232_73f0fb5008_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_25 = True
                            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                            local_t2p_l35233_c99821a0fe_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l35233_c99821a0fe_26)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l35231_75c66d4c5f_20
                            value_29 = _storage._copy_722c8d56560652(value_28, False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l35232_73f0fb5008_23
                            value_32 = _storage._copy_722c8d56560652(value_31, False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l35233_c99821a0fe_26
                            value_35 = _storage._copy_722c8d56560652(value_34, False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(True)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_30, value_33, value_36, value_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = local_t2p_l35233_c99821a0fe_26
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = value_40
                    value_42 = _roots.keep(value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_43 = _Cell("document")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(True)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("documentElement")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l35234_fd15bc3e24_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l35234_fd15bc3e24_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_50 = "lang"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        local_t2p_l35235_7310bb2d32_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l35235_7310bb2d32_51)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l35220_3ce1ef0d69_0.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _storage._copy_722c8d56560652(value_53, False)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("id")
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            local_t2p_l35236_d4652778bb_57 = value_57
                            _roots.scopes[-1].append(local_t2p_l35236_d4652778bb_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l35234_fd15bc3e24_48
                            value_60 = _storage._copy_722c8d56560652(value_59, False)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l35235_7310bb2d32_51
                            value_63 = _storage._copy_722c8d56560652(value_62, False)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l35236_d4652778bb_57
                            value_66 = _storage._copy_722c8d56560652(value_65, False)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(True)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_61, value_64, value_67, value_68)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_70 = local_t2p_l35236_d4652778bb_57
                        value_71 = _storage._copy_722c8d56560652(value_70, False)
                        _stmt_stack[-1].append(value_71)
                        value_72 = value_71
                    value_73 = _roots.keep(value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_74 = _Cell("document")
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(True)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l35237_e5ed8f849f_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l35237_e5ed8f849f_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_78 = "title"
                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                        local_t2p_l35238_31c7bff5b8_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l35238_31c7bff5b8_79)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_81 = local_t2p_l35221_3378c641a3_1.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell("welcomeTitle")
                            _stmt_stack[-1].append(value_85)
                            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, value_85)
                            _stmt_stack[-1].append(value_86)
                            local_t2p_l35239_747c4ee5ac_86 = value_86
                            _roots.scopes[-1].append(local_t2p_l35239_747c4ee5ac_86)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l35237_e5ed8f849f_76
                            value_89 = _storage._copy_722c8d56560652(value_88, False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l35238_31c7bff5b8_79
                            value_92 = _storage._copy_722c8d56560652(value_91, False)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l35239_747c4ee5ac_86
                            value_95 = _storage._copy_722c8d56560652(value_94, False)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(True)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_90, value_93, value_96, value_97)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_99 = local_t2p_l35239_747c4ee5ac_86
                        value_100 = _storage._copy_722c8d56560652(value_99, False)
                        _stmt_stack[-1].append(value_100)
                        value_101 = value_100
                    value_102 = _roots.keep(value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l35229_1bf0d1eb21_12
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("takeNotice")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(0.0)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(False)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(True)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l35220_3ce1ef0d69_0.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _storage._copy_722c8d56560652(value_110, False)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l35222_834a7ea0ce_2.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l35223_37ac068045_3.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                def value_117(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__9a8877372e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_118 = capture0.get()
                        value_119 = _storage._copy_722c8d56560652(value_118, True)
                        value_120 = _Cell(value_119)
                        value_121 = capture1.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture2.get()
                        value_124 = _Cell(value_123)
                        return value_117(value_120, value_122, value_124)
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__9a8877372e, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__9a8877372e), (state, capture0, capture1, capture2,))
                value_125 = _roots.keep(value_117(value_112, value_114, value_116))
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_105, value_106, value_107, value_108, value_109, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_128)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l35229_1bf0d1eb21_12
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                with _roots.heap.scope_context:
                    try:
                        value_136 = _Vector([], 0)
                        local_t2p_l35240_305497b114_136 = _roots.bind(_Cell(value_136))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = _roots.keep(local_t2p_l35240_305497b114_136)
                    value_139 = value_138
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("takeNotice")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(True)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_133, value_135, value_140, value_141, value_142)
                _stmt_stack[-1].append(value_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_144 = local_t2p_l35230_b5b96a9b99_16
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                with _roots.heap.scope_context:
                    try:
                        value_146 = local_t2p_l35220_3ce1ef0d69_0.get()
                        value_147 = _storage._copy_722c8d56560652(value_146, False)
                        local_t2p_l35241_0698dae80c_147 = value_147
                        _roots.scopes[-1].append(local_t2p_l35241_0698dae80c_147)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l35241_0698dae80c_147
                        value_150 = _storage._copy_722c8d56560652(value_149, False)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = "onAccountState"
                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_151, value_154)
                        _stmt_stack[-1].append(value_155)
                        local_t2p_l35242_31600fb06e_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l35242_31600fb06e_155)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_157 = local_t2p_l35241_0698dae80c_147
                        value_158 = _storage._copy_722c8d56560652(value_157, False)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = local_t2p_l35242_31600fb06e_155
                        value_161 = _storage._copy_722c8d56560652(value_160, False)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_159, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l35243_9fdc844669_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l35243_9fdc844669_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = local_t2p_l35243_9fdc844669_163
                    value_166 = _storage._copy_722c8d56560652(value_165, False)
                    _stmt_stack[-1].append(value_166)
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = local_t2p_l35241_0698dae80c_147
                    value_169 = _storage._copy_722c8d56560652(value_168, False)
                    _stmt_stack[-1].append(value_169)
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = local_t2p_l35242_31600fb06e_155
                    value_172 = _storage._copy_722c8d56560652(value_171, False)
                    _stmt_stack[-1].append(value_172)
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_174 = _Cell("")
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(1.0)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell("")
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(False)
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(True)
                            _stmt_stack[-1].append(value_178)
                            value_179 = local_t2p_l35224_ed9d994fc8_4.get()
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = local_t2p_l35225_f5ab5e186a_5.get()
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l35229_1bf0d1eb21_12
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            def value_185(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__dce37818e9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_186 = capture0.get()
                                    value_187 = _Cell(value_186)
                                    value_188 = capture1.get()
                                    value_189 = _Cell(value_188)
                                    value_190 = capture2.get()
                                    value_191 = _Cell(value_190)
                                    return value_185(value_187, value_189, value_191)
                                return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__dce37818e9, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__dce37818e9), (state, capture0, capture1, capture2,))
                            value_192 = _roots.keep(value_185(value_180, value_182, value_184))
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_174, value_175, value_176, value_177, value_178, value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = _roots.keep(_Vector([value_195], 1))
                            local_t2p_l35244_8503f78082_196 = _roots.bind(_Cell(value_196))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_198 = _roots.keep(local_t2p_l35244_8503f78082_196)
                        value_199 = value_198
                    value_200 = _Cell(value_199)
                    _stmt_stack[-1].append(value_200)
                    value_201 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_167, value_170, value_173, value_200)
                    _stmt_stack[-1].append(value_201)
                    value_202 = value_201
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_145, value_203)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_205 = _Cell("")
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(0.0)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("")
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(False)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(True)
                _stmt_stack[-1].append(value_209)
                value_210 = local_t2p_l35223_37ac068045_3.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = local_t2p_l35230_b5b96a9b99_16
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                def value_214(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__2b104fda94(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_215 = capture0.get()
                        value_216 = _Cell(value_215)
                        value_217 = capture1.get()
                        value_218 = _Cell(value_217)
                        return value_214(value_216, value_218)
                    return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__2b104fda94, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__2b104fda94), (state, capture0, capture1,))
                value_219 = _roots.keep(value_214(value_211, value_213))
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_205, value_206, value_207, value_208, value_209, value_220)
                _stmt_stack[-1].append(value_221)
                _roots.operands[0].append(value_221)
                return value_221
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_222)
                return value_222
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__323ce95ae7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__323ce95ae7(state, local_t2p_l35348_325fd31466_0, local_t2p_l35349_db662c467e_1, local_t2p_l35350_52aac9129a_2, local_t2p_l35351_77716e5397_3, local_t2p_l35352_eb81be9d1f_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__323ce95ae7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__323ce95ae7, unit_17812333fffb, unit_51fda80c043a
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__323ce95ae7:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__323ce95ae7 = True
    with state._heap.frame(state, (local_t2p_l35348_325fd31466_0, local_t2p_l35349_db662c467e_1, local_t2p_l35350_52aac9129a_2, local_t2p_l35351_77716e5397_3, local_t2p_l35352_eb81be9d1f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l35348_325fd31466_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l35352_eb81be9d1f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35349_db662c467e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35350_52aac9129a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35352_eb81be9d1f_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__15a070852e(state, value_7, value_9, value_12, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__aea55ff27b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__aea55ff27b(state, local_t2p_l35455_7a01ec7e25_0, local_t2p_l35456_d12b28969d_1, local_t2p_l35457_052479bf6e_2, local_t2p_l35458_f68b36487d_3):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__aea55ff27b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aea55ff27b, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aea55ff27b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__aea55ff27b = True
    with state._heap.frame(state, (local_t2p_l35455_7a01ec7e25_0, local_t2p_l35456_d12b28969d_1, local_t2p_l35457_052479bf6e_2, local_t2p_l35458_f68b36487d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l35455_7a01ec7e25_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = _Vector([], 0)
                                local_t2p_l35459_06ad6e99f8_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l35459_06ad6e99f8_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("skip")
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(True)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_10, value_15, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_19)
                    value_20 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91(state) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91, unit_be0ea09531ef
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__73c7a840e7(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
