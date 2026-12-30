# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26(state) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26, unit_50eada227e89, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26:
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e26a168d26 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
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
                value_4 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
                value_7 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__7722c5e24f = False
def fn_apps_desktop_src_client_WelcomePage_tsx__7722c5e24f(state, local_t2p_l33780_bbfd02cb30_0, local_t2p_l33781_62dbeaa2a8_1, local_t2p_l33782_57388e07f8_2, local_t2p_l33783_7d4226fc59_3, local_t2p_l33784_cd0104c477_4, local_t2p_l33785_9148182863_5, local_t2p_l33786_ba803f362f_6, local_t2p_l33787_32b0929c5f_7, local_t2p_l33788_1052e407c9_8, local_t2p_l33789_6cb8c0a119_9, local_t2p_l33790_760ec401a9_10):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__7722c5e24f"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7722c5e24f, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7722c5e24f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__7722c5e24f = True
    with state._heap.frame(state, (local_t2p_l33780_bbfd02cb30_0, local_t2p_l33781_62dbeaa2a8_1, local_t2p_l33782_57388e07f8_2, local_t2p_l33783_7d4226fc59_3, local_t2p_l33784_cd0104c477_4, local_t2p_l33785_9148182863_5, local_t2p_l33786_ba803f362f_6, local_t2p_l33787_32b0929c5f_7, local_t2p_l33788_1052e407c9_8, local_t2p_l33789_6cb8c0a119_9, local_t2p_l33790_760ec401a9_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l33780_bbfd02cb30_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("current")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "key"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_21)
                        value_23 = value_22
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l33791_c3053af939_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l33791_c3053af939_24)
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
                    value_26 = local_t2p_l33791_c3053af939_24
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28)
                    if value_29:
                        value_31 = local_t2p_l33791_c3053af939_24
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_30 = value_32
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l33790_760ec401a9_10.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = _storage._copy_722c8d56560652(value_33, False)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("attempt")
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_38, value_40)
                                value_42 = value_41
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l33792_a0d2664d1b_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l33792_a0d2664d1b_43)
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
                            value_45 = local_t2p_l33792_a0d2664d1b_43
                            value_46 = _storage._copy_722c8d56560652(value_45, False)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47)
                            if value_48:
                                value_50 = local_t2p_l33780_bbfd02cb30_0.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell("current")
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = "entry"
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_56, value_59)
                                value_61 = value_60
                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
                                _stmt_stack[-1].append(value_62)
                                value_49 = value_62
                            else:
                                value_63 = local_t2p_l33792_a0d2664d1b_43
                                value_64 = _storage._copy_722c8d56560652(value_63, False)
                                _stmt_stack[-1].append(value_64)
                                value_49 = value_64
                            value_65 = _roots.keep(value_49)
                        value_30 = value_65
                    value_66 = _roots.keep(value_30)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67)
                if value_68:
                    try:
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_69)
                        return value_69
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                        value_70 = local_t2p_l33782_57388e07f8_2.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l33793_4af7ec84f4_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l33793_4af7ec84f4_72)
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
                        value_74 = "current"
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                        local_t2p_l33794_4f55aeb557_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l33794_4f55aeb557_75)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_77 = local_t2p_l33790_760ec401a9_10.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _storage._copy_722c8d56560652(value_77, False)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("attempt")
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, value_80)
                            _stmt_stack[-1].append(value_81)
                            local_t2p_l33795_147c9038ed_81 = value_81
                            _roots.scopes[-1].append(local_t2p_l33795_147c9038ed_81)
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
                            value_83 = local_t2p_l33793_4af7ec84f4_72
                            value_84 = _storage._copy_722c8d56560652(value_83, False)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l33794_4f55aeb557_75
                            value_87 = _storage._copy_722c8d56560652(value_86, False)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l33795_147c9038ed_81
                            value_90 = _storage._copy_722c8d56560652(value_89, False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(True)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_85, value_88, value_91, value_92)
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
                        value_94 = local_t2p_l33795_147c9038ed_81
                        value_95 = _storage._copy_722c8d56560652(value_94, False)
                        _stmt_stack[-1].append(value_95)
                        value_96 = value_95
                    value_97 = _roots.keep(value_96)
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
                value_98 = local_t2p_l33781_62dbeaa2a8_1.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l33790_760ec401a9_10.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _storage._copy_722c8d56560652(value_104, False)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("attempt")
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _roots.keep(_Vector([value_109], 1))
                        local_t2p_l33796_6bbdd27249_110 = _roots.bind(_Cell(value_110))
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
                    value_112 = _roots.keep(local_t2p_l33796_6bbdd27249_110)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("setAttempt")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(True)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_101, value_103, value_114, value_115, value_116)
                _stmt_stack[-1].append(value_117)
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
                value_118 = local_t2p_l33783_7d4226fc59_3.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                with _roots.heap.scope_context:
                    try:
                        value_124 = False
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_124,))
                        value_126 = _Cell(value_125)
                        value_127 = _Vector([value_126], 1)
                        local_t2p_l33797_1916cf1589_127 = _roots.bind(_Cell(value_127))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_129 = _roots.keep(local_t2p_l33797_1916cf1589_127)
                    value_130 = value_129
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("setStarting")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(True)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_121, value_123, value_131, value_132, value_133)
                _stmt_stack[-1].append(value_134)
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
                value_135 = local_t2p_l33784_cd0104c477_4.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_141)
                                local_t2p_l33798_1ff4abd124_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l33798_1ff4abd124_141)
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
                                value_143 = local_t2p_l33798_1ff4abd124_141
                                value_144 = _storage._copy_722c8d56560652(value_143, False)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell("status")
                                _stmt_stack[-1].append(value_146)
                                value_147 = "idle"
                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_145, value_146, value_149)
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
                            value_151 = local_t2p_l33798_1ff4abd124_141
                            value_152 = _storage._copy_722c8d56560652(value_151, False)
                            _stmt_stack[-1].append(value_152)
                            value_153 = value_152
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _roots.keep(_Vector([value_154], 1))
                        local_t2p_l33799_071fd4dee6_155 = _roots.bind(_Cell(value_155))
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
                    value_157 = _roots.keep(local_t2p_l33799_071fd4dee6_155)
                    value_158 = value_157
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell("setCopyFeedback")
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(True)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_138, value_140, value_159, value_160, value_161)
                _stmt_stack[-1].append(value_162)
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
                value_163 = local_t2p_l33785_9148182863_5.get()
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_169 = local_t2p_l33790_760ec401a9_10.get()
                                _stmt_stack[-1].append(value_169)
                                value_170 = _storage._copy_722c8d56560652(value_169, False)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("attempt")
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_174, value_176)
                                value_178 = value_177
                                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
                                _stmt_stack[-1].append(value_179)
                                local_t2p_l33800_7a1805db93_179 = value_179
                                _roots.scopes[-1].append(local_t2p_l33800_7a1805db93_179)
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
                            value_181 = local_t2p_l33800_7a1805db93_179
                            value_182 = _storage._copy_722c8d56560652(value_181, False)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_183)
                            if value_184:
                                value_186 = local_t2p_l33800_7a1805db93_179
                                value_187 = _storage._copy_722c8d56560652(value_186, False)
                                _stmt_stack[-1].append(value_187)
                                value_185 = value_187
                            else:
                                value_188 = local_t2p_l33790_760ec401a9_10.get()
                                _stmt_stack[-1].append(value_188)
                                value_189 = _storage._copy_722c8d56560652(value_188, False)
                                _stmt_stack[-1].append(value_189)
                                value_190 = _Cell(value_189)
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell("attempt")
                                _stmt_stack[-1].append(value_191)
                                value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_190, value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = _Cell("phase")
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_193, value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = "cancelled"
                                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_196, value_199)
                                value_201 = value_200
                                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_201,))
                                _stmt_stack[-1].append(value_202)
                                value_185 = value_202
                            value_203 = _roots.keep(value_185)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_204)
                        if value_205:
                            value_207 = "entry"
                            value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                            _stmt_stack[-1].append(value_208)
                            value_206 = value_208
                        else:
                            value_209 = "account"
                            value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
                            _stmt_stack[-1].append(value_210)
                            value_206 = value_210
                        value_211 = _Cell(value_206)
                        _stmt_stack[-1].append(value_211)
                        value_212 = _roots.keep(_Vector([value_211], 1))
                        local_t2p_l33801_66d4b59fdf_212 = _roots.bind(_Cell(value_212))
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
                    value_214 = _roots.keep(local_t2p_l33801_66d4b59fdf_212)
                    value_215 = value_214
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("navigate")
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(True)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_166, value_168, value_216, value_217, value_218)
                _stmt_stack[-1].append(value_219)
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
                value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_220)
                return value_220
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__6ad506a6a7 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__6ad506a6a7(state, local_t2p_l33832_85336713e8_0, local_t2p_l33833_b3b3ab02ce_1, local_t2p_l33834_b411db53be_2, local_t2p_l33835_38cfed51d4_3, local_t2p_l33836_2eb23e5f52_4, local_t2p_l33837_f4f25196e6_5, local_t2p_l33838_e0c2136009_6, local_t2p_l33839_a9bb3fe08e_7, local_t2p_l33840_df4e84853a_8, local_t2p_l33841_d0f8cc7f2f_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__6ad506a6a7"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6ad506a6a7, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6ad506a6a7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__6ad506a6a7 = True
    with state._heap.frame(state, (local_t2p_l33832_85336713e8_0, local_t2p_l33833_b3b3ab02ce_1, local_t2p_l33834_b411db53be_2, local_t2p_l33835_38cfed51d4_3, local_t2p_l33836_2eb23e5f52_4, local_t2p_l33837_f4f25196e6_5, local_t2p_l33838_e0c2136009_6, local_t2p_l33839_a9bb3fe08e_7, local_t2p_l33840_df4e84853a_8, local_t2p_l33841_d0f8cc7f2f_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33841_d0f8cc7f2f_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_12)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__bbbc0326ee = False
def fn_apps_desktop_src_client_WelcomePage_tsx__bbbc0326ee(state, local_t2p_l33907_c59318ea46_0, local_t2p_l33908_2dd1126fe4_1, local_t2p_l33909_0ff01bd616_2, local_t2p_l33910_5a0ba2e5a2_3, local_t2p_l33911_c45efc9a9e_4, local_t2p_l33912_8e5dbe5660_5, local_t2p_l33913_225955982d_6, local_t2p_l33914_f7976aeab2_7, local_t2p_l33915_70595a915b_8, local_t2p_l33916_81bfb30b27_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__bbbc0326ee"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bbbc0326ee, unit_6e84211e0868, unit_a28d0c353178, unit_a3f5c78ce292, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bbbc0326ee:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__bbbc0326ee = True
    with state._heap.frame(state, (local_t2p_l33907_c59318ea46_0, local_t2p_l33908_2dd1126fe4_1, local_t2p_l33909_0ff01bd616_2, local_t2p_l33910_5a0ba2e5a2_3, local_t2p_l33911_c45efc9a9e_4, local_t2p_l33912_8e5dbe5660_5, local_t2p_l33913_225955982d_6, local_t2p_l33914_f7976aeab2_7, local_t2p_l33915_70595a915b_8, local_t2p_l33916_81bfb30b27_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33916_81bfb30b27_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l33916_81bfb30b27_9.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l33907_c59318ea46_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l33908_2dd1126fe4_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l33909_0ff01bd616_2.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l33910_5a0ba2e5a2_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l33911_c45efc9a9e_4.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l33912_8e5dbe5660_5.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l33913_225955982d_6.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l33914_f7976aeab2_7.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l33915_70595a915b_8.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__6d94f75c80(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _storage._copy_722c8d56560652(value_38, True)
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture3.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture4.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture5.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture6.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture7.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture8.get()
                                value_56 = _Cell(value_55)
                                return value_37(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56)
                            return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__6d94f75c80, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__6d94f75c80), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_57 = _roots.keep(value_37(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_58)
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
                        value_60 = local_t2p_l33916_81bfb30b27_9.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l33907_c59318ea46_0.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l33908_2dd1126fe4_1.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l33909_0ff01bd616_2.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l33910_5a0ba2e5a2_3.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l33911_c45efc9a9e_4.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l33912_8e5dbe5660_5.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l33913_225955982d_6.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l33914_f7976aeab2_7.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l33915_70595a915b_8.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9):
                                return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__c46fa9e45a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                            def clone():
                                value_82 = capture0.get()
                                value_83 = _storage._copy_722c8d56560652(value_82, True)
                                value_84 = _Cell(value_83)
                                value_85 = capture1.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture2.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture3.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture4.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture5.get()
                                value_94 = _Cell(value_93)
                                value_95 = capture6.get()
                                value_96 = _Cell(value_95)
                                value_97 = capture7.get()
                                value_98 = _Cell(value_97)
                                value_99 = capture8.get()
                                value_100 = _Cell(value_99)
                                return value_81(value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100)
                            return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__c46fa9e45a, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__c46fa9e45a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_101 = _roots.keep(value_81(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80))
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_61, value_102)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__69e3434b38 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__69e3434b38(state, local_t2p_l33999_4e87b24997_0, local_t2p_l34000_58e4143373_1, local_t2p_l34001_a0e29fed0c_2, local_t2p_l34002_c18183105d_3, local_t2p_l34003_7ea1d5abe6_4, local_t2p_l34004_24bb6e5967_5, local_t2p_l34005_a47c542d6f_6, local_t2p_l34006_f61031da7b_7, local_t2p_l34007_cef6a86b94_8, local_t2p_l34008_251eaa8483_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__69e3434b38"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__69e3434b38, unit_a28d0c353178, unit_a3f5c78ce292, unit_be0ea09531ef, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__69e3434b38:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__69e3434b38 = True
    with state._heap.frame(state, (local_t2p_l33999_4e87b24997_0, local_t2p_l34000_58e4143373_1, local_t2p_l34001_a0e29fed0c_2, local_t2p_l34002_c18183105d_3, local_t2p_l34003_7ea1d5abe6_4, local_t2p_l34004_24bb6e5967_5, local_t2p_l34005_a47c542d6f_6, local_t2p_l34006_f61031da7b_7, local_t2p_l34007_cef6a86b94_8, local_t2p_l34008_251eaa8483_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34008_251eaa8483_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l34006_f61031da7b_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("current")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19)
                value_21 = not (value_20)
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_12, value_24)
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
                value_26 = local_t2p_l34008_251eaa8483_9.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l33999_4e87b24997_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34000_58e4143373_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l34001_a0e29fed0c_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l34002_c18183105d_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l34003_7ea1d5abe6_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34004_24bb6e5967_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34005_a47c542d6f_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l34006_f61031da7b_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l34007_cef6a86b94_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__7d6ea243d7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _storage._copy_722c8d56560652(value_48, True)
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        return value_47(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66)
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__7d6ea243d7, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__7d6ea243d7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_67 = _roots.keep(value_47(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46))
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_68)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f0306ff591 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f0306ff591(state, local_t2p_l34074_bdca8dceab_0, local_t2p_l34075_7e861b8864_1, local_t2p_l34076_a9f3f695dd_2, local_t2p_l34077_e9242995a4_3, local_t2p_l34078_b7298022ef_4, local_t2p_l34079_8d23a3618d_5, local_t2p_l34080_26d1b06e3f_6, local_t2p_l34081_4f9c655994_7, local_t2p_l34082_ad62bea09a_8, local_t2p_l34083_c5b51677cc_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f0306ff591"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f0306ff591, unit_978244ecfe9e, unit_a28d0c353178, unit_bb8e3355b0d6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f0306ff591:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f0306ff591 = True
    with state._heap.frame(state, (local_t2p_l34074_bdca8dceab_0, local_t2p_l34075_7e861b8864_1, local_t2p_l34076_a9f3f695dd_2, local_t2p_l34077_e9242995a4_3, local_t2p_l34078_b7298022ef_4, local_t2p_l34079_8d23a3618d_5, local_t2p_l34080_26d1b06e3f_6, local_t2p_l34081_4f9c655994_7, local_t2p_l34082_ad62bea09a_8, local_t2p_l34083_c5b51677cc_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34079_8d23a3618d_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    try:
                        value_17 = True
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l34084_a94ed16c5c_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l34084_a94ed16c5c_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("setBusy")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_16, value_24, value_25, value_26)
                _stmt_stack[-1].append(value_27)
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
                value_28 = local_t2p_l34083_c5b51677cc_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34074_bdca8dceab_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l34075_7e861b8864_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l34076_a9f3f695dd_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l34077_e9242995a4_3.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l34078_b7298022ef_4.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l34079_8d23a3618d_5.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l34080_26d1b06e3f_6.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l34081_4f9c655994_7.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l34082_ad62bea09a_8.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__a8f26b494b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _storage._copy_722c8d56560652(value_50, True)
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture3.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture4.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture5.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture6.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture7.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture8.get()
                        value_68 = _Cell(value_67)
                        return value_49(value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__a8f26b494b, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__a8f26b494b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_69 = _roots.keep(value_49(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_70)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__96b8d98cc0 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__96b8d98cc0(state, local_t2p_l34542_0fb140266d_0, local_t2p_l34543_cec3a8a62e_1, local_t2p_l34544_02cdfa30fb_2, local_t2p_l34545_8aa4db605a_3, local_t2p_l34546_e955e93af5_4, local_t2p_l34547_eff3778224_5, local_t2p_l34548_7d7ac9f591_6, local_t2p_l34549_ca55b923ef_7, local_t2p_l34550_24e6975d15_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__96b8d98cc0"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__96b8d98cc0, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__96b8d98cc0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__96b8d98cc0 = True
    with state._heap.frame(state, (local_t2p_l34542_0fb140266d_0, local_t2p_l34543_cec3a8a62e_1, local_t2p_l34544_02cdfa30fb_2, local_t2p_l34545_8aa4db605a_3, local_t2p_l34546_e955e93af5_4, local_t2p_l34547_eff3778224_5, local_t2p_l34548_7d7ac9f591_6, local_t2p_l34549_ca55b923ef_7, local_t2p_l34550_24e6975d15_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34550_24e6975d15_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_11, value_13)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__5c2acff1b3 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__5c2acff1b3(state, local_t2p_l34570_a7629e0f18_0, local_t2p_l34571_9cd1a2c946_1, local_t2p_l34572_9353e065f3_2, local_t2p_l34573_41f9e69976_3, local_t2p_l34574_51f5659fb7_4, local_t2p_l34575_42aaf2a70d_5, local_t2p_l34576_d48f159628_6, local_t2p_l34577_47a231d517_7, local_t2p_l34578_5e6e47a08e_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__5c2acff1b3"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5c2acff1b3, unit_4db93d484f69, unit_a28d0c353178, unit_a3f5c78ce292, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5c2acff1b3:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_b as unit_4db93d484f69
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5c2acff1b3 = True
    with state._heap.frame(state, (local_t2p_l34570_a7629e0f18_0, local_t2p_l34571_9cd1a2c946_1, local_t2p_l34572_9353e065f3_2, local_t2p_l34573_41f9e69976_3, local_t2p_l34574_51f5659fb7_4, local_t2p_l34575_42aaf2a70d_5, local_t2p_l34576_d48f159628_6, local_t2p_l34577_47a231d517_7, local_t2p_l34578_5e6e47a08e_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34578_5e6e47a08e_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l34578_5e6e47a08e_8.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l34570_a7629e0f18_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l34571_9cd1a2c946_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l34572_9353e065f3_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l34573_41f9e69976_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l34574_51f5659fb7_4.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l34575_42aaf2a70d_5.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l34576_d48f159628_6.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l34577_47a231d517_7.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        def value_34(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                            def invoke(argument8):
                                return unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__00810cc7b9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                            def clone():
                                value_35 = capture0.get()
                                value_36 = _storage._copy_722c8d56560652(value_35, True)
                                value_37 = _Cell(value_36)
                                value_38 = capture1.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture2.get()
                                value_41 = _Cell(value_40)
                                value_42 = capture3.get()
                                value_43 = _Cell(value_42)
                                value_44 = capture4.get()
                                value_45 = _Cell(value_44)
                                value_46 = capture5.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture6.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture7.get()
                                value_51 = _Cell(value_50)
                                return value_34(value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                            return _Function(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__00810cc7b9, invoke, clone, state._function_code(unit_4db93d484f69.fn_apps_desktop_src_client_WelcomePage_tsx__00810cc7b9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                        value_52 = _roots.keep(value_34(value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33))
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_53)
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
                        value_55 = local_t2p_l34578_5e6e47a08e_8.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l34570_a7629e0f18_0.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l34571_9cd1a2c946_1.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l34572_9353e065f3_2.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l34573_41f9e69976_3.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l34574_51f5659fb7_4.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l34575_42aaf2a70d_5.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l34576_d48f159628_6.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l34577_47a231d517_7.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        def value_74(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                            def invoke(argument8):
                                return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8a2131b73e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                            def clone():
                                value_75 = capture0.get()
                                value_76 = _storage._copy_722c8d56560652(value_75, True)
                                value_77 = _Cell(value_76)
                                value_78 = capture1.get()
                                value_79 = _Cell(value_78)
                                value_80 = capture2.get()
                                value_81 = _Cell(value_80)
                                value_82 = capture3.get()
                                value_83 = _Cell(value_82)
                                value_84 = capture4.get()
                                value_85 = _Cell(value_84)
                                value_86 = capture5.get()
                                value_87 = _Cell(value_86)
                                value_88 = capture6.get()
                                value_89 = _Cell(value_88)
                                value_90 = capture7.get()
                                value_91 = _Cell(value_90)
                                return value_74(value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91)
                            return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8a2131b73e, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8a2131b73e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                        value_92 = _roots.keep(value_74(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73))
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_56, value_93)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__4d3e4baa98 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__4d3e4baa98(state, local_t2p_l34636_75aef72ae3_0, local_t2p_l34637_4d73a7c619_1, local_t2p_l34638_e8e25005dc_2, local_t2p_l34639_e4c6d5b2df_3, local_t2p_l34640_237b2184fe_4, local_t2p_l34641_db93c29746_5, local_t2p_l34642_84a2805e4f_6, local_t2p_l34643_e696b8d831_7, local_t2p_l34644_77aae05b61_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__4d3e4baa98"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4d3e4baa98, unit_6e84211e0868, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4d3e4baa98:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__4d3e4baa98 = True
    with state._heap.frame(state, (local_t2p_l34636_75aef72ae3_0, local_t2p_l34637_4d73a7c619_1, local_t2p_l34638_e8e25005dc_2, local_t2p_l34639_e4c6d5b2df_3, local_t2p_l34640_237b2184fe_4, local_t2p_l34641_db93c29746_5, local_t2p_l34642_84a2805e4f_6, local_t2p_l34643_e696b8d831_7, local_t2p_l34644_77aae05b61_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34644_77aae05b61_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l34644_77aae05b61_8.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34636_75aef72ae3_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l34637_4d73a7c619_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34638_e8e25005dc_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l34639_e4c6d5b2df_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l34640_237b2184fe_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l34641_db93c29746_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l34642_84a2805e4f_6.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l34643_e696b8d831_7.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__d3579aba11(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_722c8d56560652(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture2.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture3.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture4.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture5.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture6.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture7.get()
                        value_50 = _Cell(value_49)
                        return value_33(value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50)
                    return _Function(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__d3579aba11, invoke, clone, state._function_code(unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__d3579aba11), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_51 = _roots.keep(value_33(value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32))
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_11, value_15, value_52)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__a4037b669b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__a4037b669b(state, local_t2p_l34749_20c550f907_0, local_t2p_l34750_f58907c7c9_1, local_t2p_l34751_de2cfed434_2, local_t2p_l34752_af0df308fb_3, local_t2p_l34753_d8ef07a7be_4, local_t2p_l34754_8263f67fad_5, local_t2p_l34755_aa6666f424_6, local_t2p_l34756_7e62d75d76_7, local_t2p_l34757_367161aa03_8, local_t2p_l34758_1d75c5a2ea_9):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__a4037b669b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a4037b669b, unit_967f0af1c07f, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a4037b669b:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__a4037b669b = True
    with state._heap.frame(state, (local_t2p_l34749_20c550f907_0, local_t2p_l34750_f58907c7c9_1, local_t2p_l34751_de2cfed434_2, local_t2p_l34752_af0df308fb_3, local_t2p_l34753_d8ef07a7be_4, local_t2p_l34754_8263f67fad_5, local_t2p_l34755_aa6666f424_6, local_t2p_l34756_7e62d75d76_7, local_t2p_l34757_367161aa03_8, local_t2p_l34758_1d75c5a2ea_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34757_367161aa03_8.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34758_1d75c5a2ea_9.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l34759_16c6f3ef3d_16 = value_16
                _roots.scopes[-1].append(local_t2p_l34759_16c6f3ef3d_16)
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
                value_18 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l34759_16c6f3ef3d_16
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l34749_20c550f907_0.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l34750_f58907c7c9_1.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l34751_de2cfed434_2.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l34752_af0df308fb_3.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l34753_d8ef07a7be_4.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l34754_8263f67fad_5.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l34755_aa6666f424_6.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l34756_7e62d75d76_7.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            def value_39(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                                def invoke(argument8):
                                    return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__a90257401a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                                def clone():
                                    value_40 = capture0.get()
                                    value_41 = _storage._copy_722c8d56560652(value_40, True)
                                    value_42 = _Cell(value_41)
                                    value_43 = capture1.get()
                                    value_44 = _Cell(value_43)
                                    value_45 = capture2.get()
                                    value_46 = _Cell(value_45)
                                    value_47 = capture3.get()
                                    value_48 = _Cell(value_47)
                                    value_49 = capture4.get()
                                    value_50 = _Cell(value_49)
                                    value_51 = capture5.get()
                                    value_52 = _Cell(value_51)
                                    value_53 = capture6.get()
                                    value_54 = _Cell(value_53)
                                    value_55 = capture7.get()
                                    value_56 = _Cell(value_55)
                                    return value_39(value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56)
                                return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__a90257401a, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__a90257401a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                            value_57 = _roots.keep(value_39(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38))
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_21, value_58)
                            _stmt_stack[-1].append(value_59)
                            raise _Return(value_59)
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
                    except _Thrown as value_19:
                        if value_19.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l34760_d2d573cb41_59 = _roots.bind(_Cell(value_19.value))
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l34759_16c6f3ef3d_16
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l34760_d2d573cb41_59.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _storage._copy_722c8d56560652(value_63, False)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_62, value_65)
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
                                    value_67 = local_t2p_l34759_16c6f3ef3d_16
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    raise _Return(value_69)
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
                except BaseException as value_19:
                    value_18 = value_19
                if not isinstance(value_18, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_18):
                            pass
                    except BaseException as value_19:
                        value_18 = value_19
                if value_18 is not None:
                    raise value_18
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__37578d6549 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__37578d6549(state, local_t2p_l34994_6d07c49def_0, local_t2p_l34995_f96637b5bd_1, local_t2p_l34996_5d95865548_2, local_t2p_l34997_0809f7e352_3, local_t2p_l34998_42eadad09c_4, local_t2p_l34999_67ae3e0f86_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__37578d6549"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__37578d6549, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__37578d6549:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__37578d6549 = True
    with state._heap.frame(state, (local_t2p_l34994_6d07c49def_0, local_t2p_l34995_f96637b5bd_1, local_t2p_l34996_5d95865548_2, local_t2p_l34997_0809f7e352_3, local_t2p_l34998_42eadad09c_4, local_t2p_l34999_67ae3e0f86_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l34999_67ae3e0f86_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_8, value_10)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__66667aebcc = False
def fn_apps_desktop_src_client_WelcomePage_tsx__66667aebcc(state, local_t2p_l35041_de5fba0185_0, local_t2p_l35042_8c18fdb593_1, local_t2p_l35043_75e071faa4_2, local_t2p_l35044_232590465e_3, local_t2p_l35045_079aad5183_4, local_t2p_l35046_8992ba0554_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__66667aebcc"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__66667aebcc, unit_17812333fffb, unit_967f0af1c07f, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__66667aebcc:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_d as unit_17812333fffb
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__66667aebcc = True
    with state._heap.frame(state, (local_t2p_l35041_de5fba0185_0, local_t2p_l35042_8c18fdb593_1, local_t2p_l35043_75e071faa4_2, local_t2p_l35044_232590465e_3, local_t2p_l35045_079aad5183_4, local_t2p_l35046_8992ba0554_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l35046_8992ba0554_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l35046_8992ba0554_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l35041_de5fba0185_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l35042_8c18fdb593_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l35043_75e071faa4_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l35044_232590465e_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l35045_079aad5183_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        def value_25(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__6dfb8db59d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_26 = capture0.get()
                                value_27 = _storage._copy_722c8d56560652(value_26, True)
                                value_28 = _Cell(value_27)
                                value_29 = capture1.get()
                                value_30 = _Cell(value_29)
                                value_31 = capture2.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture3.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture4.get()
                                value_36 = _Cell(value_35)
                                return value_25(value_28, value_30, value_32, value_34, value_36)
                            return _Function(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__6dfb8db59d, invoke, clone, state._function_code(unit_17812333fffb.fn_apps_desktop_src_client_WelcomePage_tsx__6dfb8db59d), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_37 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_38)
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
                        value_40 = local_t2p_l35046_8992ba0554_5.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l35041_de5fba0185_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l35042_8c18fdb593_1.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l35043_75e071faa4_2.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l35044_232590465e_3.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l35045_079aad5183_4.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        def value_53(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__c764c850ea(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_54 = capture0.get()
                                value_55 = _storage._copy_722c8d56560652(value_54, True)
                                value_56 = _Cell(value_55)
                                value_57 = capture1.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture2.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture3.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture4.get()
                                value_64 = _Cell(value_63)
                                return value_53(value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__c764c850ea, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__c764c850ea), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_65 = _roots.keep(value_53(value_44, value_46, value_48, value_50, value_52))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_66)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__867104e432 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__867104e432(state, local_t2p_l35394_4119d54398_0, local_t2p_l35395_7174905838_1, local_t2p_l35396_036c43538e_2, local_t2p_l35397_25e375a688_3, local_t2p_l35398_f2ac53c558_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__867104e432"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__867104e432, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__867104e432:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__867104e432 = True
    with state._heap.frame(state, (local_t2p_l35394_4119d54398_0, local_t2p_l35395_7174905838_1, local_t2p_l35396_036c43538e_2, local_t2p_l35397_25e375a688_3, local_t2p_l35398_f2ac53c558_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = local_t2p_l35394_4119d54398_0.get()
                                value_7 = _storage._copy_722c8d56560652(value_6, False)
                                local_t2p_l35399_6207fd744e_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l35399_6207fd744e_7)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l35399_6207fd744e_7
                                value_10 = _storage._copy_722c8d56560652(value_9, False)
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = "analytics"
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_14)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l35400_c9dc0e2300_15 = value_15
                                _roots.scopes[-1].append(local_t2p_l35400_c9dc0e2300_15)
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
                                value_17 = local_t2p_l35399_6207fd744e_7
                                value_18 = _storage._copy_722c8d56560652(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l35400_c9dc0e2300_15
                                value_21 = _storage._copy_722c8d56560652(value_20, False)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l35401_5154390bdb_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l35401_5154390bdb_23)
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
                            value_25 = local_t2p_l35401_5154390bdb_23
                            value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                            value_27 = value_26 == 0
                            value_28 = value_27
                            if not value_27:
                                value_29 = local_t2p_l35401_5154390bdb_23
                                value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                                value_31 = value_30 == 1
                                value_28 = value_31
                            if value_28:
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_33)
                                value_32 = value_33
                            else:
                                value_34 = local_t2p_l35401_5154390bdb_23
                                value_35 = _storage._copy_722c8d56560652(value_34, False)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l35399_6207fd744e_7
                                value_38 = _storage._copy_722c8d56560652(value_37, False)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l35400_c9dc0e2300_15
                                value_41 = _storage._copy_722c8d56560652(value_40, False)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_43 = "auth_page_click"
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        def value_46():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    _stmt_stack[-1].append(value_47)
                                                    local_t2p_l35402_4f07a96cac_47 = value_47
                                                    _roots.scopes[-1].append(local_t2p_l35402_4f07a96cac_47)
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l35402_4f07a96cac_47
                                                    value_50 = _storage._copy_722c8d56560652(value_49, False)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell("button_name")
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = "api-key"
                                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_51, value_52, value_55)
                                                value_57 = local_t2p_l35402_4f07a96cac_47
                                                value_58 = _storage._copy_722c8d56560652(value_57, False)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = value_58
                                            return value_59
                                        value_60 = _roots.keep(value_46())
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _roots.keep(_Vector([value_45, value_61], 2))
                                        local_t2p_l35403_1efde9a342_62 = _roots.bind(_Cell(value_62))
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
                                    value_64 = _roots.keep(local_t2p_l35403_1efde9a342_62)
                                    value_65 = value_64
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_39, value_42, value_66)
                                _stmt_stack[-1].append(value_67)
                                value_32 = value_67
                            value_68 = _roots.keep(value_32)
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
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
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
                value_71 = local_t2p_l35395_7174905838_1.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                with _roots.heap.scope_context:
                    try:
                        value_77 = "key"
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                        value_79 = _Cell(value_78)
                        value_80 = _Vector([value_79], 1)
                        local_t2p_l35404_13003293c3_80 = _roots.bind(_Cell(value_80))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = _roots.keep(local_t2p_l35404_13003293c3_80)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("navigate")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_76, value_84, value_85, value_86)
                _stmt_stack[-1].append(value_87)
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
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_88)
                return value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
