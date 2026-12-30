# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b85bc7c3a = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b85bc7c3a(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b85bc7c3a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b85bc7c3a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b85bc7c3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b85bc7c3a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_25c8a6ec1f = False
def fn____npm_cache_packages_e149b34141797f1bdf_25c8a6ec1f(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_25c8a6ec1f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_25c8a6ec1f, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_25c8a6ec1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_25c8a6ec1f = True
    with state._heap.frame(state, (local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_5():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_6 = local_t2p_l340_8671252379_3.get()
                                                            local_t2p_l341_e05c5baa67_6 = value_6
                                                            _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_6)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_8 = local_t2p_l341_e05c5baa67_6
                                                            value_9 = _Cell(value_8)
                                                            _stmt_stack[-1].append(value_9)
                                                            value_10 = "toLowerCase"
                                                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                                                            _stmt_stack[-1].append(value_11)
                                                            value_12 = _Cell(value_11)
                                                            _stmt_stack[-1].append(value_12)
                                                            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                                                            _stmt_stack[-1].append(value_13)
                                                            local_t2p_l342_b343c6b969_13 = value_13
                                                            _roots.scopes[-1].append(local_t2p_l342_b343c6b969_13)
                                                        with _roots.heap.statement_context:
                                                            value_15 = local_t2p_l341_e05c5baa67_6
                                                            value_16 = _Cell(value_15)
                                                            _stmt_stack[-1].append(value_16)
                                                            value_17 = local_t2p_l342_b343c6b969_13
                                                            value_18 = _Cell(value_17)
                                                            _stmt_stack[-1].append(value_18)
                                                            value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                                                            _stmt_stack[-1].append(value_19)
                                                            local_t2p_l343_a5205c3b57_19 = value_19
                                                            _roots.scopes[-1].append(local_t2p_l343_a5205c3b57_19)
                                                        value_21 = local_t2p_l343_a5205c3b57_19
                                                        value_22 = _Cell(value_21)
                                                        _stmt_stack[-1].append(value_22)
                                                        value_23 = local_t2p_l341_e05c5baa67_6
                                                        value_24 = _Cell(value_23)
                                                        _stmt_stack[-1].append(value_24)
                                                        value_25 = local_t2p_l342_b343c6b969_13
                                                        value_26 = _Cell(value_25)
                                                        _stmt_stack[-1].append(value_26)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_27 = _Vector([], 0)
                                                                local_t2p_l344_14dfc5db96_27 = _roots.bind(_Cell(value_27))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_29 = _roots.keep(local_t2p_l344_14dfc5db96_27)
                                                            value_30 = value_29
                                                        value_31 = _Cell(value_30)
                                                        _stmt_stack[-1].append(value_31)
                                                        value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = value_32
                                                    local_t2p_l345_3f7dd99a61_33 = value_33
                                                    _roots.scopes[-1].append(local_t2p_l345_3f7dd99a61_33)
                                                _stmt_stack.append([])
                                                try:
                                                    value_35 = local_t2p_l345_3f7dd99a61_33
                                                    value_36 = _Cell(value_35)
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = "trim"
                                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = _Cell(value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_36, value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    local_t2p_l346_6915abd1f2_40 = value_40
                                                    _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_40)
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
                                                    value_42 = local_t2p_l345_3f7dd99a61_33
                                                    value_43 = _Cell(value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = local_t2p_l346_6915abd1f2_40
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_43, value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    local_t2p_l347_8684e3be51_46 = value_46
                                                    _roots.scopes[-1].append(local_t2p_l347_8684e3be51_46)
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
                                                value_48 = local_t2p_l347_8684e3be51_46
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = local_t2p_l345_3f7dd99a61_33
                                                value_51 = _Cell(value_50)
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = local_t2p_l346_6915abd1f2_40
                                                value_53 = _Cell(value_52)
                                                _stmt_stack[-1].append(value_53)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_54 = _Vector([], 0)
                                                        local_t2p_l348_5ae7dcd2e8_54 = _roots.bind(_Cell(value_54))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_56 = _roots.keep(local_t2p_l348_5ae7dcd2e8_54)
                                                    value_57 = value_56
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_49, value_51, value_53, value_58)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = value_59
                                            return value_60
                                        value_61 = _roots.keep(value_5())
                                        local_t2p_l349_5e2d6d5316_61 = value_61
                                        _roots.scopes[-1].append(local_t2p_l349_5e2d6d5316_61)
                                    _stmt_stack.append([])
                                    try:
                                        value_63 = local_t2p_l349_5e2d6d5316_61
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = "replace"
                                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_64, value_67)
                                        _stmt_stack[-1].append(value_68)
                                        local_t2p_l350_8dda48208b_68 = value_68
                                        _roots.scopes[-1].append(local_t2p_l350_8dda48208b_68)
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
                                        value_70 = local_t2p_l349_5e2d6d5316_61
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = local_t2p_l350_8dda48208b_68
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_71, value_73)
                                        _stmt_stack[-1].append(value_74)
                                        local_t2p_l351_b2d5fd1391_74 = value_74
                                        _roots.scopes[-1].append(local_t2p_l351_b2d5fd1391_74)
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
                                    value_76 = local_t2p_l351_b2d5fd1391_74
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l349_5e2d6d5316_61
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l350_8dda48208b_68
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_82 = _Cell("/[^\\w\\s-]/g")
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = ""
                                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _roots.keep(_Vector([value_84, value_87], 2))
                                            local_t2p_l352_a99d0414e6_88 = _roots.bind(_Cell(value_88))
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
                                        value_90 = _roots.keep(local_t2p_l352_a99d0414e6_88)
                                        value_91 = value_90
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = value_93
                                local_t2p_l353_e7ab0aad91_94 = value_94
                                _roots.scopes[-1].append(local_t2p_l353_e7ab0aad91_94)
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l353_e7ab0aad91_94
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = "replace"
                                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_97, value_100)
                                _stmt_stack[-1].append(value_101)
                                local_t2p_l354_3cc7795cc5_101 = value_101
                                _roots.scopes[-1].append(local_t2p_l354_3cc7795cc5_101)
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
                                value_103 = local_t2p_l353_e7ab0aad91_94
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = local_t2p_l354_3cc7795cc5_101
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_104, value_106)
                                _stmt_stack[-1].append(value_107)
                                local_t2p_l355_f589554cb5_107 = value_107
                                _roots.scopes[-1].append(local_t2p_l355_f589554cb5_107)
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
                            value_109 = local_t2p_l355_f589554cb5_107
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l353_e7ab0aad91_94
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = local_t2p_l354_3cc7795cc5_101
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_115 = _Cell("/[\\s_-]+/g")
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = "-"
                                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _roots.keep(_Vector([value_117, value_120], 2))
                                    local_t2p_l356_bd67c8ae33_121 = _roots.bind(_Cell(value_121))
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
                                value_123 = _roots.keep(local_t2p_l356_bd67c8ae33_121)
                                value_124 = value_123
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_110, value_112, value_114, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = value_126
                        local_t2p_l357_942e417ea2_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l357_942e417ea2_127)
                    _stmt_stack.append([])
                    try:
                        value_129 = local_t2p_l357_942e417ea2_127
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = "replace"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_130, value_133)
                        _stmt_stack[-1].append(value_134)
                        local_t2p_l358_0a0b7adb78_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l358_0a0b7adb78_134)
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
                        value_136 = local_t2p_l357_942e417ea2_127
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l358_0a0b7adb78_134
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_137, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l359_4d42653e51_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l359_4d42653e51_140)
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
                    value_142 = local_t2p_l359_4d42653e51_140
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = local_t2p_l357_942e417ea2_127
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = local_t2p_l358_0a0b7adb78_134
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_148 = _Cell("/^-+|-+$/g")
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = ""
                            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _roots.keep(_Vector([value_150, value_153], 2))
                            local_t2p_l360_0fb3d2e78f_154 = _roots.bind(_Cell(value_154))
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
                        value_156 = _roots.keep(local_t2p_l360_0fb3d2e78f_154)
                        value_157 = value_156
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_143, value_145, value_147, value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = value_159
                _roots.operands[0].append(value_160)
                return value_160
            try:
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_161)
                return value_161
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_22b154aea3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_22b154aea3(state, local_t2p_l549_ee579b0f4e_0, local_t2p_l550_f2642d36b1_1, local_t2p_l551_4aa9d21e64_2, local_t2p_l552_26016538c9_3, local_t2p_l553_2a47907632_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_22b154aea3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_22b154aea3, unit_232313f05355, unit_3d0c4d3b503e, unit_71a4a3d5067f, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a6ebd21cccb4, unit_ac73ed8aef22, unit_b64f2ca93958, unit_d0e6c0871e2b, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_22b154aea3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_22b154aea3 = True
    with state._heap.frame(state, (local_t2p_l549_ee579b0f4e_0, local_t2p_l550_f2642d36b1_1, local_t2p_l551_4aa9d21e64_2, local_t2p_l552_26016538c9_3, local_t2p_l553_2a47907632_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("checks")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l554_0f472eb6b2_8 = value_8
                _roots.scopes[-1].append(local_t2p_l554_0f472eb6b2_8)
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
                value_10 = _Cell("hasChecks")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l555_dfdcbc3755_12 = value_12
                _roots.scopes[-1].append(local_t2p_l555_dfdcbc3755_12)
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
                value_14 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:8658")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("function isPlainObject(o) {\n    if (isObject(o) === false)\n        return false;\n    // modified constructor\n    const ctor = o.constructor;\n    if (ctor === undefined)\n        return true;\n    if (typeof ctor !== \"function\")\n        return true;\n    // modified prototype\n    const prot = ctor.prototype;\n    if (isObject(prot) === false)\n        return false;\n    // ctor doesn't have static `isPrototypeOf`\n    if (Object.prototype.hasOwnProperty.call(prot, \"isPrototypeOf\") === false) {\n        return false;\n    }\n    return true;\n}")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_20()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_14, value_15, value_16, value_17, value_18, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l553_2a47907632_4.get()
                        value_28 = _Cell(value_27)
                        value_29 = _Vector([value_28], 1)
                        local_t2p_l556_15b400df29_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l556_15b400df29_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                value_39 = not (value_38)
                value_40 = value_39
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = _Cell("Error")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(True)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        with _roots.heap.scope_context:
                            try:
                                value_48 = "Invalid input to extend: expected a plain object"
                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                value_50 = _Cell(value_49)
                                value_51 = _Vector([value_50], 1)
                                local_t2p_l557_e2803761bd_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l557_e2803761bd_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_47, value_55)
                        _stmt_stack[-1].append(value_56)
                        raise _Thrown("_exception_e18b50ad06c684", value_56, True)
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
                value_57 = local_t2p_l554_0f472eb6b2_8
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l552_26016538c9_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("_zod")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("def")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("checks")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_69)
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
                value_71 = local_t2p_l555_dfdcbc3755_12
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l554_0f472eb6b2_8
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l558_a50ee4c0e6_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l558_a50ee4c0e6_75)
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
                    value_77 = local_t2p_l558_a50ee4c0e6_75
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_78)
                    if value_79:
                        value_81 = local_t2p_l554_0f472eb6b2_8
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("length")
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = 0.0
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("Gt")
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_87, value_90, value_91)
                        value_93 = value_92
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                        _stmt_stack[-1].append(value_94)
                        value_80 = value_94
                    else:
                        value_95 = local_t2p_l558_a50ee4c0e6_75
                        value_80 = value_95
                    value_96 = _roots.keep(value_80)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_97)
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
                value_99 = local_t2p_l555_dfdcbc3755_12
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_102)
                if value_103:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_104 = _Cell("existingShape")
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(False)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_104, value_105)
                            _stmt_stack[-1].append(value_106)
                            local_t2p_l559_2c535902bc_106 = _roots.bind(_Cell(value_106))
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
                            value_108 = local_t2p_l559_2c535902bc_106.get()
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232")
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell("sourceShape")
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(1.0)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell("function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}")
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(True)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(True)
                            _stmt_stack[-1].append(value_115)
                            def value_116():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_116()
                                return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
                            value_117 = _roots.keep(value_116())
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_110, value_111, value_112, value_113, value_114, value_115, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            with _roots.heap.scope_context:
                                try:
                                    value_123 = local_t2p_l552_26016538c9_3.get()
                                    value_124 = _Cell(value_123)
                                    value_125 = _Vector([value_124], 1)
                                    local_t2p_l560_5d6fc149fa_125 = _roots.bind(_Cell(value_125))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_127 = _roots.keep(local_t2p_l560_5d6fc149fa_125)
                                value_128 = value_127
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell("sourceShape")
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(True)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_120, value_122, value_129, value_130, value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_133)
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_135 = _Cell("Reflect")
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell(True)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_135, value_136)
                                            _stmt_stack[-1].append(value_137)
                                            local_t2p_l561_b018810c9d_137 = value_137
                                            _roots.scopes[-1].append(local_t2p_l561_b018810c9d_137)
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
                                            value_139 = local_t2p_l561_b018810c9d_137
                                            value_140 = _Cell(value_139)
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = "ownKeys"
                                            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_140, value_143)
                                            _stmt_stack[-1].append(value_144)
                                            local_t2p_l562_5ff29ab6b7_144 = value_144
                                            _roots.scopes[-1].append(local_t2p_l562_5ff29ab6b7_144)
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
                                            value_146 = local_t2p_l561_b018810c9d_137
                                            value_147 = _Cell(value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = local_t2p_l562_5ff29ab6b7_144
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_147, value_149)
                                            _stmt_stack[-1].append(value_150)
                                            local_t2p_l563_4270d02cdb_150 = value_150
                                            _roots.scopes[-1].append(local_t2p_l563_4270d02cdb_150)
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
                                        value_152 = local_t2p_l563_4270d02cdb_150
                                        value_153 = _Cell(value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = local_t2p_l561_b018810c9d_137
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = local_t2p_l562_5ff29ab6b7_144
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        def value_158():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_159 = local_t2p_l553_2a47907632_4.get()
                                                    value_160 = _Cell(value_159)
                                                    value_161 = _Vector([value_160], 1)
                                                    local_t2p_l564_efa1141083_161 = _roots.bind(_Cell(value_161))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_163 = _roots.keep(local_t2p_l564_efa1141083_161)
                                                value_164 = value_163
                                            return value_164
                                        value_165 = _roots.keep(value_158())
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_153, value_155, value_157, value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = value_167
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_169)
                                    _stmt_stack[-1].append(value_170)
                                    local_t2p_l565_579a05e406_170 = _roots.bind(_Cell(value_170))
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
                                    value_172 = local_t2p_l565_579a05e406_170.get()
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_173, value_174)
                                    local_t2p_l566_9f1d9cc683_175 = value_175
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
                                    value_177 = None
                                    try:
                                        try:
                                            def value_179():
                                                nonlocal local_t2p_l566_9f1d9cc683_175
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_180 = local_t2p_l566_9f1d9cc683_175
                                                            value_181 = value_180 >= 0.0
                                                            value_182 = value_181
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_182:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_183 = local_t2p_l565_579a05e406_170.get()
                                                                    _stmt_stack[-1].append(value_183)
                                                                    value_184 = _Cell(value_183)
                                                                    _stmt_stack[-1].append(value_184)
                                                                    value_185 = local_t2p_l566_9f1d9cc683_175
                                                                    value_186 = _Cell(value_185)
                                                                    _stmt_stack[-1].append(value_186)
                                                                    value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_184, value_186)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    local_t2p_l567_87123bd059_187 = value_187
                                                                    _roots.scopes[-1].append(local_t2p_l567_87123bd059_187)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_189 = _Cell("Object")
                                                                            _stmt_stack[-1].append(value_189)
                                                                            value_190 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_190)
                                                                            value_191 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_189, value_190)
                                                                            _stmt_stack[-1].append(value_191)
                                                                            local_t2p_l568_4d938ee070_191 = value_191
                                                                            _roots.scopes[-1].append(local_t2p_l568_4d938ee070_191)
                                                                        with _roots.heap.statement_context:
                                                                            value_193 = local_t2p_l568_4d938ee070_191
                                                                            value_194 = _Cell(value_193)
                                                                            _stmt_stack[-1].append(value_194)
                                                                            value_195 = "getOwnPropertyDescriptor"
                                                                            value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                                                                            _stmt_stack[-1].append(value_196)
                                                                            value_197 = _Cell(value_196)
                                                                            _stmt_stack[-1].append(value_197)
                                                                            value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_194, value_197)
                                                                            _stmt_stack[-1].append(value_198)
                                                                            local_t2p_l569_e4066fede4_198 = value_198
                                                                            _roots.scopes[-1].append(local_t2p_l569_e4066fede4_198)
                                                                        with _roots.heap.statement_context:
                                                                            value_200 = local_t2p_l568_4d938ee070_191
                                                                            value_201 = _Cell(value_200)
                                                                            _stmt_stack[-1].append(value_201)
                                                                            value_202 = local_t2p_l569_e4066fede4_198
                                                                            value_203 = _Cell(value_202)
                                                                            _stmt_stack[-1].append(value_203)
                                                                            value_204 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_201, value_203)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            local_t2p_l570_031a6232cd_204 = value_204
                                                                            _roots.scopes[-1].append(local_t2p_l570_031a6232cd_204)
                                                                        value_206 = local_t2p_l570_031a6232cd_204
                                                                        value_207 = _Cell(value_206)
                                                                        _stmt_stack[-1].append(value_207)
                                                                        value_208 = local_t2p_l568_4d938ee070_191
                                                                        value_209 = _Cell(value_208)
                                                                        _stmt_stack[-1].append(value_209)
                                                                        value_210 = local_t2p_l569_e4066fede4_198
                                                                        value_211 = _Cell(value_210)
                                                                        _stmt_stack[-1].append(value_211)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_212 = local_t2p_l559_2c535902bc_106.get()
                                                                                _stmt_stack[-1].append(value_212)
                                                                                value_213 = _Cell(value_212)
                                                                                _stmt_stack[-1].append(value_213)
                                                                                value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                                                                                _stmt_stack[-1].append(value_214)
                                                                                value_215 = _Cell(value_214)
                                                                                _stmt_stack[-1].append(value_215)
                                                                                value_216 = local_t2p_l567_87123bd059_187
                                                                                value_217 = _Cell(value_216)
                                                                                _stmt_stack[-1].append(value_217)
                                                                                value_218 = _roots.keep(_Vector([value_215, value_217], 2))
                                                                                local_t2p_l571_1d9b267f7c_218 = _roots.bind(_Cell(value_218))
                                                                            value_220 = _roots.keep(local_t2p_l571_1d9b267f7c_218)
                                                                            value_221 = value_220
                                                                        value_222 = _Cell(value_221)
                                                                        _stmt_stack[-1].append(value_222)
                                                                        value_223 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_207, value_209, value_211, value_222)
                                                                        _stmt_stack[-1].append(value_223)
                                                                        value_224 = value_223
                                                                    value_225 = _Cell(value_224)
                                                                    _stmt_stack[-1].append(value_225)
                                                                    value_226 = _Cell("undefined")
                                                                    _stmt_stack[-1].append(value_226)
                                                                    value_227 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_227)
                                                                    value_228 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_226, value_227)
                                                                    _stmt_stack[-1].append(value_228)
                                                                    value_229 = _Cell(value_228)
                                                                    _stmt_stack[-1].append(value_229)
                                                                    value_230 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_225, value_229)
                                                                    value_231 = not (value_230)
                                                                    value_232 = value_231
                                                                    value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_232,))
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = _Cell(value_233)
                                                                    _stmt_stack[-1].append(value_234)
                                                                    value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_234)
                                                                    if value_235:
                                                                        with _roots.heap.statement_context:
                                                                            value_236 = _Cell("Error")
                                                                            _stmt_stack[-1].append(value_236)
                                                                            value_237 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_237)
                                                                            value_238 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_236, value_237)
                                                                            _stmt_stack[-1].append(value_238)
                                                                            value_239 = _Cell(value_238)
                                                                            _stmt_stack[-1].append(value_239)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_240 = "Cannot overwrite keys on object schemas containing refinements. Use `.safeExtend()` instead."
                                                                                    value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
                                                                                    value_242 = _Cell(value_241)
                                                                                    value_243 = _Vector([value_242], 1)
                                                                                    local_t2p_l572_9c6a68fa26_243 = _roots.bind(_Cell(value_243))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_245 = _roots.keep(local_t2p_l572_9c6a68fa26_243)
                                                                                value_246 = value_245
                                                                            value_247 = _Cell(value_246)
                                                                            _stmt_stack[-1].append(value_247)
                                                                            value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_239, value_247)
                                                                            _stmt_stack[-1].append(value_248)
                                                                            raise _Thrown("_exception_e18b50ad06c684", value_248, True)
                                                                    else:
                                                                        pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_249 = local_t2p_l565_579a05e406_170.get()
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell(value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = local_t2p_l566_9f1d9cc683_175
                                                                value_252 = value_251 + 1.0
                                                                value_253 = _Cell(value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_250, value_253)
                                                                local_t2p_l566_9f1d9cc683_175 = value_254
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_179()
                                        except _Thrown as value_178:
                                            if value_178.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l573_faea95a5e7_254 = _roots.bind(_Cell(value_178.value))
                                                    with _roots.heap.statement_context:
                                                        value_256 = None
                                                        try:
                                                            try:
                                                                def value_258():
                                                                    nonlocal local_t2p_l566_9f1d9cc683_175
                                                                    with _roots.heap.statement_context:
                                                                        value_259 = local_t2p_l565_579a05e406_170.get()
                                                                        _stmt_stack[-1].append(value_259)
                                                                        value_260 = _Cell(value_259)
                                                                        _stmt_stack[-1].append(value_260)
                                                                        value_261 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_260)
                                                                value_258()
                                                            except _Thrown as value_257:
                                                                if value_257.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l574_0796ad2be3_261 = _roots.bind(_Cell(value_257.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_257:
                                                            value_256 = value_257
                                                        if not isinstance(value_256, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_256):
                                                                    pass
                                                            except BaseException as value_257:
                                                                value_256 = value_257
                                                        if value_256 is not None:
                                                            raise value_256
                                                    with _roots.heap.statement_context:
                                                        value_263 = local_t2p_l573_faea95a5e7_254.get()
                                                        _stmt_stack[-1].append(value_263)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_263, True)
                                            else:
                                                raise
                                    except BaseException as value_178:
                                        value_177 = value_178
                                    if not isinstance(value_177, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_177):
                                                def value_264():
                                                    nonlocal local_t2p_l566_9f1d9cc683_175
                                                    with _roots.heap.statement_context:
                                                        value_265 = local_t2p_l565_579a05e406_170.get()
                                                        _stmt_stack[-1].append(value_265)
                                                        value_266 = _Cell(value_265)
                                                        _stmt_stack[-1].append(value_266)
                                                        value_267 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_266)
                                                value_264()
                                        except BaseException as value_178:
                                            value_177 = value_178
                                    if value_177 is not None:
                                        raise value_177
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_268 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11451")
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell("clone")
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(3.0)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell("function clone(inst, def, params) {\n    const cl = new inst._zod.constr(def ?? inst._zod.def);\n    if (!def || params?.parent)\n        cl._zod.parent = inst;\n    return cl;\n}")
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(True)
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(True)
                _stmt_stack[-1].append(value_273)
                def value_274():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_274()
                    return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f), (state, ))
                value_275 = _roots.keep(value_274())
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_268, value_269, value_270, value_271, value_272, value_273, value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_281 = local_t2p_l552_26016538c9_3.get()
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6525")
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell("mergeDefs")
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(0.0)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell("function mergeDefs(...defs) {\n    const mergedDescriptors = {};\n    for (const def of defs) {\n        const descriptors = Object.getOwnPropertyDescriptors(def);\n        Object.assign(mergedDescriptors, descriptors);\n    }\n    return Object.defineProperties({}, mergedDescriptors);\n}")
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell(True)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(True)
                        _stmt_stack[-1].append(value_288)
                        def value_289():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_289()
                            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007), (state, ))
                        value_290 = _roots.keep(value_289())
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_283, value_284, value_285, value_286, value_287, value_288, value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_296 = local_t2p_l552_26016538c9_3.get()
                                _stmt_stack[-1].append(value_296)
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                value_298 = _Cell("_zod")
                                _stmt_stack[-1].append(value_298)
                                value_299 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_297, value_298)
                                _stmt_stack[-1].append(value_299)
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = _Cell("def")
                                _stmt_stack[-1].append(value_301)
                                value_302 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_300, value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_304 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_304)
                                        local_t2p_l575_47f4bb310b_304 = value_304
                                        _roots.scopes[-1].append(local_t2p_l575_47f4bb310b_304)
                                    with _roots.heap.statement_context:
                                        value_306 = local_t2p_l575_47f4bb310b_304
                                        value_307 = _Cell(value_306)
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = _Cell("shape")
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:16846")
                                        _stmt_stack[-1].append(value_309)
                                        value_310 = _Cell("extended")
                                        _stmt_stack[-1].append(value_310)
                                        value_311 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_311)
                                        value_312 = _Cell("function extended(schema, shape) {\n    const newShape = {};\n    mirrorShape(newShape, schema, Reflect.ownKeys(sourceShape(schema)));\n    mirrorProps(newShape, shape);\n    return newShape;\n}")
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = _Cell(True)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _Cell(True)
                                        _stmt_stack[-1].append(value_314)
                                        def value_315():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_315()
                                            return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3), (state, ))
                                        value_316 = _roots.keep(value_315())
                                        value_317 = _Cell(value_316)
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_309, value_310, value_311, value_312, value_313, value_314, value_317)
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = _Cell(value_318)
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = _Cell(value_320)
                                        _stmt_stack[-1].append(value_321)
                                        def value_322():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_323 = local_t2p_l552_26016538c9_3.get()
                                                    value_324 = _Cell(value_323)
                                                    value_325 = local_t2p_l553_2a47907632_4.get()
                                                    value_326 = _Cell(value_325)
                                                    value_327 = _Vector([value_324, value_326], 2)
                                                    local_t2p_l576_40d0b7954d_327 = _roots.bind(_Cell(value_327))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_329 = _roots.keep(local_t2p_l576_40d0b7954d_327)
                                                value_330 = value_329
                                            return value_330
                                        value_331 = _roots.keep(value_322())
                                        value_332 = _Cell(value_331)
                                        _stmt_stack[-1].append(value_332)
                                        value_333 = _Cell("extended")
                                        _stmt_stack[-1].append(value_333)
                                        value_334 = _Cell(True)
                                        _stmt_stack[-1].append(value_334)
                                        value_335 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_319, value_321, value_332, value_333, value_334)
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = _Cell(value_335)
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_307, value_308, value_336)
                                    value_338 = local_t2p_l575_47f4bb310b_304
                                    value_339 = value_338
                                value_340 = _Cell(value_339)
                                _stmt_stack[-1].append(value_340)
                                value_341 = _roots.keep(_Vector([value_303, value_340], 2))
                                local_t2p_l577_ad277bd12b_341 = _roots.bind(_Cell(value_341))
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
                            value_343 = _roots.keep(local_t2p_l577_ad277bd12b_341)
                            value_344 = value_343
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell("mergeDefs")
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell(True)
                        _stmt_stack[-1].append(value_347)
                        value_348 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_293, value_295, value_345, value_346, value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = _roots.keep(_Vector([value_282, value_349], 2))
                        local_t2p_l578_3cf192e1e4_350 = _roots.bind(_Cell(value_350))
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
                    value_352 = _roots.keep(local_t2p_l578_3cf192e1e4_350)
                    value_353 = value_352
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell("clone")
                _stmt_stack[-1].append(value_355)
                value_356 = _Cell(True)
                _stmt_stack[-1].append(value_356)
                value_357 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_278, value_280, value_354, value_355, value_356)
                _stmt_stack[-1].append(value_357)
                raise _Return(value_357)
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
                value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_358)
                raise _Return(value_358)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f87a6b74a7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f87a6b74a7(state, local_t2p_l720_5eb1284116_0, local_t2p_l721_7cc20d5e03_1, local_t2p_l722_eadf510c11_2, local_t2p_l723_b1605f31d7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f87a6b74a7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f87a6b74a7, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f87a6b74a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f87a6b74a7 = True
    with state._heap.frame(state, (local_t2p_l720_5eb1284116_0, local_t2p_l721_7cc20d5e03_1, local_t2p_l722_eadf510c11_2, local_t2p_l723_b1605f31d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("caps")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l724_f6c3da6884_7 = _roots.bind(_Cell(value_7))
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
                value_9 = local_t2p_l724_f6c3da6884_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l725_4c74794d5e_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l725_4c74794d5e_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_17)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l723_b1605f31d7_3.get()
                                local_t2p_l726_e7c44aaf9c_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l726_e7c44aaf9c_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = local_t2p_l726_e7c44aaf9c_19
                            value_22 = value_21.tag
                            value_23 = value_22 == 0
                            value_24 = value_23
                            if not value_23:
                                value_25 = local_t2p_l726_e7c44aaf9c_19
                                value_26 = value_25.tag
                                value_27 = value_26 == 1
                                value_24 = value_27
                            if value_24:
                                with _roots.heap.scope_context:
                                    try:
                                        value_29 = _Vector([], 0)
                                        local_t2p_l727_e2574c6b2b_29 = _roots.bind(_Cell(value_29))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_31 = _roots.keep(local_t2p_l727_e2574c6b2b_29)
                                    value_32 = value_31
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_33)
                                _stmt_stack[-1].append(value_34)
                                value_28 = value_34
                            else:
                                value_35 = local_t2p_l726_e7c44aaf9c_19
                                value_28 = value_35
                            value_36 = _roots.keep(value_28)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l728_caa1846780_38 = _roots.bind(_Cell(value_38))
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
                        value_40 = local_t2p_l728_caa1846780_38.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(0.0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_41, value_42)
                        local_t2p_l729_b24802e782_43 = value_43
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
                        value_45 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_47 = local_t2p_l729_b24802e782_43
                                            value_48 = value_47 >= 0.0
                                            value_49 = value_48
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_49:
                                            break
                                        try:
                                            def value_50():
                                                nonlocal local_t2p_l729_b24802e782_43
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l728_caa1846780_38.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = local_t2p_l729_b24802e782_43
                                                        value_54 = _Cell(value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_52, value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        local_t2p_l730_a369769739_55 = value_55
                                                        _roots.scopes[-1].append(local_t2p_l730_a369769739_55)
                                                    with _roots.heap.statement_context:
                                                        value_57 = _Cell("d")
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _Cell(False)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_57, value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        local_t2p_l731_e461b371ea_59 = value_59
                                                        _roots.scopes[-1].append(local_t2p_l731_e461b371ea_59)
                                                    with _roots.heap.statement_context:
                                                        value_61 = _Cell("max")
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell(False)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_61, value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        local_t2p_l732_e28acc78b3_63 = value_63
                                                        _roots.scopes[-1].append(local_t2p_l732_e28acc78b3_63)
                                                    with _roots.heap.statement_context:
                                                        value_65 = local_t2p_l731_e461b371ea_59
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = local_t2p_l730_a369769739_55
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _Cell("_zod")
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = _Cell(value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = _Cell("def")
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_71, value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_74)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_76 = _Cell("/_(length|size)$|_equals$/")
                                                                _stmt_stack[-1].append(value_76)
                                                                value_77 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_76)
                                                                _stmt_stack[-1].append(value_77)
                                                                local_t2p_l733_6213e045f8_77 = value_77
                                                                _roots.scopes[-1].append(local_t2p_l733_6213e045f8_77)
                                                            with _roots.heap.statement_context:
                                                                value_79 = local_t2p_l733_6213e045f8_77
                                                                value_80 = _Cell(value_79)
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = "test"
                                                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = _Cell(value_82)
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_80, value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                local_t2p_l734_5594816b35_84 = value_84
                                                                _roots.scopes[-1].append(local_t2p_l734_5594816b35_84)
                                                            with _roots.heap.statement_context:
                                                                value_86 = local_t2p_l733_6213e045f8_77
                                                                value_87 = _Cell(value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = local_t2p_l734_5594816b35_84
                                                                value_89 = _Cell(value_88)
                                                                _stmt_stack[-1].append(value_89)
                                                                value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_87, value_89)
                                                                _stmt_stack[-1].append(value_90)
                                                                local_t2p_l735_f2e3b34d93_90 = value_90
                                                                _roots.scopes[-1].append(local_t2p_l735_f2e3b34d93_90)
                                                            value_92 = local_t2p_l735_f2e3b34d93_90
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = local_t2p_l733_6213e045f8_77
                                                            value_95 = _Cell(value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = local_t2p_l734_5594816b35_84
                                                            value_97 = _Cell(value_96)
                                                            _stmt_stack[-1].append(value_97)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_98 = local_t2p_l731_e461b371ea_59
                                                                    value_99 = _Cell(value_98)
                                                                    _stmt_stack[-1].append(value_99)
                                                                    value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                                                                    _stmt_stack[-1].append(value_100)
                                                                    value_101 = _Cell(value_100)
                                                                    _stmt_stack[-1].append(value_101)
                                                                    value_102 = _Cell("check")
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                                                                    _stmt_stack[-1].append(value_103)
                                                                    value_104 = _Cell(value_103)
                                                                    _stmt_stack[-1].append(value_104)
                                                                    value_105 = _roots.keep(_Vector([value_104], 1))
                                                                    local_t2p_l736_ceda6febf0_105 = _roots.bind(_Cell(value_105))
                                                                value_107 = _roots.keep(local_t2p_l736_ceda6febf0_105)
                                                                value_108 = value_107
                                                            value_109 = _Cell(value_108)
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_93, value_95, value_97, value_109)
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = value_110
                                                        value_112 = _Cell(value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_112)
                                                        value_114 = not (value_113)
                                                        value_115 = value_114
                                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_117)
                                                        if value_118:
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_119 = local_t2p_l732_e28acc78b3_63
                                                        value_120 = _Cell(value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_121 = local_t2p_l731_e461b371ea_59
                                                                value_122 = _Cell(value_121)
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell(value_123)
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                local_t2p_l737_ae3796d40f_126 = _roots.bind(_Cell(value_126))
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_128 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_128:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_129 = local_t2p_l737_ae3796d40f_126.get()
                                                                            _stmt_stack[-1].append(value_129)
                                                                            value_130 = value_129.tag
                                                                            value_131 = value_130 == 0
                                                                            value_132 = value_131
                                                                            if not value_131:
                                                                                value_133 = local_t2p_l737_ae3796d40f_126.get()
                                                                                _stmt_stack[-1].append(value_133)
                                                                                value_134 = value_133.tag
                                                                                value_135 = value_134 == 1
                                                                                value_132 = value_135
                                                                            if value_132:
                                                                                with _roots.heap.statement_context:
                                                                                    value_136 = local_t2p_l731_e461b371ea_59
                                                                                    value_137 = _Cell(value_136)
                                                                                    _stmt_stack[-1].append(value_137)
                                                                                    value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                                                                                    _stmt_stack[-1].append(value_138)
                                                                                    value_139 = _Cell(value_138)
                                                                                    _stmt_stack[-1].append(value_139)
                                                                                    value_140 = _Cell("length")
                                                                                    _stmt_stack[-1].append(value_140)
                                                                                    value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                                                                                    _stmt_stack[-1].append(value_141)
                                                                                    local_t2p_l737_ae3796d40f_126.value = value_141
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            value_142 = local_t2p_l737_ae3796d40f_126.get()
                                                                            _stmt_stack[-1].append(value_142)
                                                                            value_143 = value_142.tag
                                                                            value_144 = value_143 == 0
                                                                            value_145 = value_144
                                                                            if not value_144:
                                                                                value_146 = local_t2p_l737_ae3796d40f_126.get()
                                                                                _stmt_stack[-1].append(value_146)
                                                                                value_147 = value_146.tag
                                                                                value_148 = value_147 == 1
                                                                                value_145 = value_148
                                                                            if value_145:
                                                                                with _roots.heap.statement_context:
                                                                                    value_149 = local_t2p_l731_e461b371ea_59
                                                                                    value_150 = _Cell(value_149)
                                                                                    _stmt_stack[-1].append(value_150)
                                                                                    value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                                                                                    _stmt_stack[-1].append(value_151)
                                                                                    value_152 = _Cell(value_151)
                                                                                    _stmt_stack[-1].append(value_152)
                                                                                    value_153 = _Cell("size")
                                                                                    _stmt_stack[-1].append(value_153)
                                                                                    value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_152, value_153)
                                                                                    _stmt_stack[-1].append(value_154)
                                                                                    local_t2p_l737_ae3796d40f_126.value = value_154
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
                                                            value_155 = local_t2p_l737_ae3796d40f_126.get()
                                                            _stmt_stack[-1].append(value_155)
                                                            value_156 = value_155
                                                        value_157 = _Cell(value_156)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_157)
                                                    with _roots.heap.statement_context:
                                                        value_159 = local_t2p_l732_e28acc78b3_63
                                                        value_160 = _Cell(value_159)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_160)
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = 0.0
                                                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_163,))
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = _Cell(value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = _Cell("Ge")
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_162, value_165, value_166)
                                                        value_168 = value_167
                                                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_168,))
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = _Cell(value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_170)
                                                        if value_171:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_172 = local_t2p_l724_f6c3da6884_7.get()
                                                                        _stmt_stack[-1].append(value_172)
                                                                        value_173 = _Cell(value_172)
                                                                        _stmt_stack[-1].append(value_173)
                                                                        value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_173)
                                                                        _stmt_stack[-1].append(value_174)
                                                                        local_t2p_l738_fd51c84d26_174 = value_174
                                                                        _roots.scopes[-1].append(local_t2p_l738_fd51c84d26_174)
                                                                    with _roots.heap.statement_context:
                                                                        value_176 = local_t2p_l738_fd51c84d26_174
                                                                        value_177 = _Cell(value_176)
                                                                        _stmt_stack[-1].append(value_177)
                                                                        value_178 = "push"
                                                                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                                                                        _stmt_stack[-1].append(value_179)
                                                                        value_180 = _Cell(value_179)
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_177, value_180)
                                                                        _stmt_stack[-1].append(value_181)
                                                                        local_t2p_l739_4aee615c49_181 = value_181
                                                                        _roots.scopes[-1].append(local_t2p_l739_4aee615c49_181)
                                                                    with _roots.heap.statement_context:
                                                                        value_183 = local_t2p_l738_fd51c84d26_174
                                                                        value_184 = _Cell(value_183)
                                                                        _stmt_stack[-1].append(value_184)
                                                                        value_185 = local_t2p_l739_4aee615c49_181
                                                                        value_186 = _Cell(value_185)
                                                                        _stmt_stack[-1].append(value_186)
                                                                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_184, value_186)
                                                                        _stmt_stack[-1].append(value_187)
                                                                        local_t2p_l740_230f100a43_187 = value_187
                                                                        _roots.scopes[-1].append(local_t2p_l740_230f100a43_187)
                                                                    value_189 = local_t2p_l740_230f100a43_187
                                                                    value_190 = _Cell(value_189)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = local_t2p_l738_fd51c84d26_174
                                                                    value_192 = _Cell(value_191)
                                                                    _stmt_stack[-1].append(value_192)
                                                                    value_193 = local_t2p_l739_4aee615c49_181
                                                                    value_194 = _Cell(value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_195 = local_t2p_l732_e28acc78b3_63
                                                                                    value_196 = _Cell(value_195)
                                                                                    _stmt_stack[-1].append(value_196)
                                                                                    value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196)
                                                                                    _stmt_stack[-1].append(value_197)
                                                                                    value_198 = _Cell(value_197)
                                                                                    _stmt_stack[-1].append(value_198)
                                                                                    value_199 = local_t2p_l730_a369769739_55
                                                                                    value_200 = _Cell(value_199)
                                                                                    _stmt_stack[-1].append(value_200)
                                                                                    value_201 = _roots.keep(_Vector([value_198, value_200], 2))
                                                                                    local_t2p_l741_e8080ec6eb_201 = _roots.bind(_Cell(value_201))
                                                                                value_203 = _roots.keep(local_t2p_l741_e8080ec6eb_201)
                                                                                value_204 = value_203
                                                                            value_205 = _Cell(value_204)
                                                                            _stmt_stack[-1].append(value_205)
                                                                            value_206 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_205)
                                                                            _stmt_stack[-1].append(value_206)
                                                                            value_207 = _Cell(value_206)
                                                                            _stmt_stack[-1].append(value_207)
                                                                            value_208 = _roots.keep(_Vector([value_207], 1))
                                                                            local_t2p_l742_10aee942ea_208 = _roots.bind(_Cell(value_208))
                                                                        value_210 = _roots.keep(local_t2p_l742_10aee942ea_208)
                                                                        value_211 = value_210
                                                                    value_212 = _Cell(value_211)
                                                                    _stmt_stack[-1].append(value_212)
                                                                    value_213 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_190, value_192, value_194, value_212)
                                                                    _stmt_stack[-1].append(value_213)
                                                                    value_214 = value_213
                                                        else:
                                                            pass
                                            value_50()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_215():
                                                nonlocal local_t2p_l729_b24802e782_43
                                                _stmt_stack.append([])
                                                try:
                                                    value_216 = local_t2p_l728_caa1846780_38.get()
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = _Cell(value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = local_t2p_l729_b24802e782_43
                                                    value_219 = value_218 + 1.0
                                                    value_220 = _Cell(value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_217, value_220)
                                                    local_t2p_l729_b24802e782_43 = value_221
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
                                            value_215()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_46:
                                if value_46.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l743_aba8945b7f_221 = _roots.bind(_Cell(value_46.value))
                                        with _roots.heap.statement_context:
                                            value_223 = None
                                            try:
                                                try:
                                                    def value_225():
                                                        nonlocal local_t2p_l729_b24802e782_43
                                                        with _roots.heap.statement_context:
                                                            value_226 = local_t2p_l728_caa1846780_38.get()
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = _Cell(value_226)
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_227)
                                                    value_225()
                                                except _Thrown as value_224:
                                                    if value_224.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l744_2ee26dfba0_228 = _roots.bind(_Cell(value_224.value))
                                                    else:
                                                        raise
                                            except BaseException as value_224:
                                                value_223 = value_224
                                            if not isinstance(value_223, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_223):
                                                        pass
                                                except BaseException as value_224:
                                                    value_223 = value_224
                                            if value_223 is not None:
                                                raise value_223
                                        _stmt_stack.append([])
                                        try:
                                            value_230 = local_t2p_l743_aba8945b7f_221.get()
                                            _stmt_stack[-1].append(value_230)
                                            raise _Thrown("_exception_e18b50ad06c684", value_230, True)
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
                        except BaseException as value_46:
                            value_45 = value_46
                        if not isinstance(value_45, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_45):
                                    _stmt_stack.append([])
                                    try:
                                        value_231 = local_t2p_l728_caa1846780_38.get()
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = _Cell(value_231)
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_232)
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
                            except BaseException as value_46:
                                value_45 = value_46
                        if value_45 is not None:
                            raise value_45
            _stmt_stack.append([])
            try:
                value_234 = local_t2p_l724_f6c3da6884_7.get()
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235)
                _stmt_stack[-1].append(value_236)
                raise _Return(value_236)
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
                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_237)
                raise _Return(value_237)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb1d901522 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb1d901522(state, local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1, local_t2p_l885_4a798794b6_2, local_t2p_l886_1e2d09f06c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb1d901522"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb1d901522, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb1d901522:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb1d901522 = True
    with state._heap.frame(state, (local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1, local_t2p_l885_4a798794b6_2, local_t2p_l886_1e2d09f06c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l887_cde8f3ad78_7 = value_7
                _roots.scopes[-1].append(local_t2p_l887_cde8f3ad78_7)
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
                value_9 = local_t2p_l887_cde8f3ad78_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l886_1e2d09f06c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_16)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l887_cde8f3ad78_7
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l888_2e85d73c00_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l888_2e85d73c00_20)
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
                        local_t2p_l889_49782b2e23_21 = 2
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_23 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l889_49782b2e23_21
                                    value_26 = value_25 == 2
                                    value_27 = value_26
                                    if value_26:
                                        value_28 = local_t2p_l888_2e85d73c00_20
                                        value_29 = "number"
                                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _storage._equal_e18b50ad06c684(value_28, value_30)
                                        value_27 = value_31
                                    if value_27:
                                        def value_32():
                                            nonlocal local_t2p_l889_49782b2e23_21
                                            try:
                                                local_t2p_l889_49782b2e23_21 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_32()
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
                                    value_33 = local_t2p_l889_49782b2e23_21
                                    value_34 = value_33 == 2
                                    value_35 = value_34
                                    if value_34:
                                        value_36 = local_t2p_l888_2e85d73c00_20
                                        value_37 = "object"
                                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _storage._equal_e18b50ad06c684(value_36, value_38)
                                        value_35 = value_39
                                    if value_35:
                                        def value_40():
                                            nonlocal local_t2p_l889_49782b2e23_21
                                            try:
                                                local_t2p_l889_49782b2e23_21 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_40()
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
                                with _roots.heap.statement_context:
                                    value_41 = local_t2p_l889_49782b2e23_21
                                    value_42 = value_41 <= 0
                                    if value_42:
                                        def value_43():
                                            nonlocal local_t2p_l889_49782b2e23_21
                                            with _roots.heap.statement_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_44 = _Cell("Number")
                                                            _stmt_stack[-1].append(value_44)
                                                            value_45 = _Cell(True)
                                                            _stmt_stack[-1].append(value_45)
                                                            value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_44, value_45)
                                                            _stmt_stack[-1].append(value_46)
                                                            local_t2p_l890_81eec5714b_46 = value_46
                                                            _roots.scopes[-1].append(local_t2p_l890_81eec5714b_46)
                                                        with _roots.heap.statement_context:
                                                            value_48 = local_t2p_l890_81eec5714b_46
                                                            value_49 = _Cell(value_48)
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = "isNaN"
                                                            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                                            _stmt_stack[-1].append(value_51)
                                                            value_52 = _Cell(value_51)
                                                            _stmt_stack[-1].append(value_52)
                                                            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                                                            _stmt_stack[-1].append(value_53)
                                                            local_t2p_l891_d1382abcb2_53 = value_53
                                                            _roots.scopes[-1].append(local_t2p_l891_d1382abcb2_53)
                                                        with _roots.heap.statement_context:
                                                            value_55 = local_t2p_l890_81eec5714b_46
                                                            value_56 = _Cell(value_55)
                                                            _stmt_stack[-1].append(value_56)
                                                            value_57 = local_t2p_l891_d1382abcb2_53
                                                            value_58 = _Cell(value_57)
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                                                            _stmt_stack[-1].append(value_59)
                                                            local_t2p_l892_9fa616feda_59 = value_59
                                                            _roots.scopes[-1].append(local_t2p_l892_9fa616feda_59)
                                                        value_61 = local_t2p_l892_9fa616feda_59
                                                        value_62 = _Cell(value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = local_t2p_l890_81eec5714b_46
                                                        value_64 = _Cell(value_63)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = local_t2p_l891_d1382abcb2_53
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_67 = local_t2p_l886_1e2d09f06c_3.get()
                                                                value_68 = _Cell(value_67)
                                                                value_69 = _Vector([value_68], 1)
                                                                local_t2p_l893_e4f1de5e53_69 = _roots.bind(_Cell(value_69))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_71 = _roots.keep(local_t2p_l893_e4f1de5e53_69)
                                                            value_72 = value_71
                                                        value_73 = _Cell(value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = value_74
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_76)
                                                    if value_77:
                                                        value_79 = "nan"
                                                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                                                        _stmt_stack[-1].append(value_80)
                                                        value_78 = value_80
                                                    else:
                                                        value_81 = "number"
                                                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                                                        _stmt_stack[-1].append(value_82)
                                                        value_78 = value_82
                                                    raise _Return(value_78)
                                        value_43()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_83 = local_t2p_l889_49782b2e23_21
                                    value_84 = value_83 <= 1
                                    if value_84:
                                        def value_85():
                                            nonlocal local_t2p_l889_49782b2e23_21
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_86 = _Cell("obj")
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = _Cell(False)
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_86, value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        local_t2p_l894_2801a66eb1_88 = _roots.bind(_Cell(value_88))
                                                    with _roots.heap.statement_context:
                                                        value_90 = local_t2p_l886_1e2d09f06c_3.get()
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = _Cell(value_92)
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_91, value_93)
                                                        value_95 = value_94
                                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_97)
                                                        if value_98:
                                                            with _roots.heap.statement_context:
                                                                value_99 = "null"
                                                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                                                                _stmt_stack[-1].append(value_100)
                                                                raise _Return(value_100)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_101 = _Cell("Array")
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = _Cell(True)
                                                                _stmt_stack[-1].append(value_102)
                                                                value_103 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_101, value_102)
                                                                _stmt_stack[-1].append(value_103)
                                                                local_t2p_l895_a5e669fba9_103 = value_103
                                                                _roots.scopes[-1].append(local_t2p_l895_a5e669fba9_103)
                                                            with _roots.heap.statement_context:
                                                                value_105 = local_t2p_l895_a5e669fba9_103
                                                                value_106 = _Cell(value_105)
                                                                _stmt_stack[-1].append(value_106)
                                                                value_107 = "isArray"
                                                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                                                                _stmt_stack[-1].append(value_108)
                                                                value_109 = _Cell(value_108)
                                                                _stmt_stack[-1].append(value_109)
                                                                value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_106, value_109)
                                                                _stmt_stack[-1].append(value_110)
                                                                local_t2p_l896_cb333022e9_110 = value_110
                                                                _roots.scopes[-1].append(local_t2p_l896_cb333022e9_110)
                                                            with _roots.heap.statement_context:
                                                                value_112 = local_t2p_l895_a5e669fba9_103
                                                                value_113 = _Cell(value_112)
                                                                _stmt_stack[-1].append(value_113)
                                                                value_114 = local_t2p_l896_cb333022e9_110
                                                                value_115 = _Cell(value_114)
                                                                _stmt_stack[-1].append(value_115)
                                                                value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_113, value_115)
                                                                _stmt_stack[-1].append(value_116)
                                                                local_t2p_l897_3dd52b6d85_116 = value_116
                                                                _roots.scopes[-1].append(local_t2p_l897_3dd52b6d85_116)
                                                            value_118 = local_t2p_l897_3dd52b6d85_116
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = local_t2p_l895_a5e669fba9_103
                                                            value_121 = _Cell(value_120)
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = local_t2p_l896_cb333022e9_110
                                                            value_123 = _Cell(value_122)
                                                            _stmt_stack[-1].append(value_123)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_124 = local_t2p_l886_1e2d09f06c_3.get()
                                                                    value_125 = _Cell(value_124)
                                                                    value_126 = _Vector([value_125], 1)
                                                                    local_t2p_l898_3a443874b5_126 = _roots.bind(_Cell(value_126))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_128 = _roots.keep(local_t2p_l898_3a443874b5_126)
                                                                value_129 = value_128
                                                            value_130 = _Cell(value_129)
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_119, value_121, value_123, value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                            value_132 = value_131
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_133)
                                                        if value_134:
                                                            with _roots.heap.statement_context:
                                                                value_135 = "array"
                                                                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                                                                _stmt_stack[-1].append(value_136)
                                                                raise _Return(value_136)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_137 = local_t2p_l894_2801a66eb1_88.get()
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = local_t2p_l886_1e2d09f06c_3.get()
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_138, value_140)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_142 = local_t2p_l894_2801a66eb1_88.get()
                                                                _stmt_stack[-1].append(value_142)
                                                                value_143 = _Cell(value_142)
                                                                _stmt_stack[-1].append(value_143)
                                                                value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143)
                                                                _stmt_stack[-1].append(value_144)
                                                                local_t2p_l899_4fde799f57_144 = _roots.bind(_Cell(value_144))
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_146 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_146:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_147 = local_t2p_l899_4fde799f57_144.get()
                                                                            _stmt_stack[-1].append(value_147)
                                                                            value_148 = _Cell(value_147)
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_148)
                                                                            if value_149:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_150():
                                                                                        nonlocal local_t2p_l889_49782b2e23_21
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_151 = _Cell("Object")
                                                                                                _stmt_stack[-1].append(value_151)
                                                                                                value_152 = _Cell(True)
                                                                                                _stmt_stack[-1].append(value_152)
                                                                                                value_153 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_151, value_152)
                                                                                                _stmt_stack[-1].append(value_153)
                                                                                                local_t2p_l900_89fe1ccc52_153 = value_153
                                                                                                _roots.scopes[-1].append(local_t2p_l900_89fe1ccc52_153)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_155 = local_t2p_l900_89fe1ccc52_153
                                                                                                value_156 = _Cell(value_155)
                                                                                                _stmt_stack[-1].append(value_156)
                                                                                                value_157 = "getPrototypeOf"
                                                                                                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                                                                                _stmt_stack[-1].append(value_158)
                                                                                                value_159 = _Cell(value_158)
                                                                                                _stmt_stack[-1].append(value_159)
                                                                                                value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_156, value_159)
                                                                                                _stmt_stack[-1].append(value_160)
                                                                                                local_t2p_l901_5009d65922_160 = value_160
                                                                                                _roots.scopes[-1].append(local_t2p_l901_5009d65922_160)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_162 = local_t2p_l900_89fe1ccc52_153
                                                                                                value_163 = _Cell(value_162)
                                                                                                _stmt_stack[-1].append(value_163)
                                                                                                value_164 = local_t2p_l901_5009d65922_160
                                                                                                value_165 = _Cell(value_164)
                                                                                                _stmt_stack[-1].append(value_165)
                                                                                                value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_163, value_165)
                                                                                                _stmt_stack[-1].append(value_166)
                                                                                                local_t2p_l902_a41dcfb6d4_166 = value_166
                                                                                                _roots.scopes[-1].append(local_t2p_l902_a41dcfb6d4_166)
                                                                                            value_168 = local_t2p_l902_a41dcfb6d4_166
                                                                                            value_169 = _Cell(value_168)
                                                                                            _stmt_stack[-1].append(value_169)
                                                                                            value_170 = local_t2p_l900_89fe1ccc52_153
                                                                                            value_171 = _Cell(value_170)
                                                                                            _stmt_stack[-1].append(value_171)
                                                                                            value_172 = local_t2p_l901_5009d65922_160
                                                                                            value_173 = _Cell(value_172)
                                                                                            _stmt_stack[-1].append(value_173)
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_174 = local_t2p_l894_2801a66eb1_88.get()
                                                                                                    _stmt_stack[-1].append(value_174)
                                                                                                    value_175 = _Cell(value_174)
                                                                                                    _stmt_stack[-1].append(value_175)
                                                                                                    value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                                                                                                    _stmt_stack[-1].append(value_176)
                                                                                                    value_177 = _Cell(value_176)
                                                                                                    _stmt_stack[-1].append(value_177)
                                                                                                    value_178 = _roots.keep(_Vector([value_177], 1))
                                                                                                    local_t2p_l903_d57d2019b6_178 = _roots.bind(_Cell(value_178))
                                                                                                value_180 = _roots.keep(local_t2p_l903_d57d2019b6_178)
                                                                                                value_181 = value_180
                                                                                            value_182 = _Cell(value_181)
                                                                                            _stmt_stack[-1].append(value_182)
                                                                                            value_183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_169, value_171, value_173, value_182)
                                                                                            _stmt_stack[-1].append(value_183)
                                                                                            value_184 = value_183
                                                                                        return value_184
                                                                                    value_185 = _roots.keep(value_150())
                                                                                    value_186 = _Cell(value_185)
                                                                                    _stmt_stack[-1].append(value_186)
                                                                                    value_187 = _Cell("Object")
                                                                                    _stmt_stack[-1].append(value_187)
                                                                                    value_188 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_188)
                                                                                    value_189 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_187, value_188)
                                                                                    _stmt_stack[-1].append(value_189)
                                                                                    value_190 = _Cell(value_189)
                                                                                    _stmt_stack[-1].append(value_190)
                                                                                    value_191 = _Cell("prototype")
                                                                                    _stmt_stack[-1].append(value_191)
                                                                                    value_192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_190, value_191)
                                                                                    _stmt_stack[-1].append(value_192)
                                                                                    value_193 = _Cell(value_192)
                                                                                    _stmt_stack[-1].append(value_193)
                                                                                    value_194 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_186, value_193)
                                                                                    value_195 = not (value_194)
                                                                                    value_196 = value_195
                                                                                    value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_196,))
                                                                                    _stmt_stack[-1].append(value_197)
                                                                                    local_t2p_l899_4fde799f57_144.value = value_197
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            value_198 = local_t2p_l899_4fde799f57_144.get()
                                                                            _stmt_stack[-1].append(value_198)
                                                                            value_199 = _Cell(value_198)
                                                                            _stmt_stack[-1].append(value_199)
                                                                            value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_199)
                                                                            if value_200:
                                                                                with _roots.heap.statement_context:
                                                                                    value_201 = local_t2p_l894_2801a66eb1_88.get()
                                                                                    _stmt_stack[-1].append(value_201)
                                                                                    value_202 = _Cell(value_201)
                                                                                    _stmt_stack[-1].append(value_202)
                                                                                    value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                                                                                    _stmt_stack[-1].append(value_203)
                                                                                    value_204 = _Cell(value_203)
                                                                                    _stmt_stack[-1].append(value_204)
                                                                                    value_205 = "constructor"
                                                                                    value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                                                                                    _stmt_stack[-1].append(value_206)
                                                                                    value_207 = _Cell(value_206)
                                                                                    _stmt_stack[-1].append(value_207)
                                                                                    value_208 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_204, value_207)
                                                                                    value_209 = value_208
                                                                                    value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_209,))
                                                                                    _stmt_stack[-1].append(value_210)
                                                                                    local_t2p_l899_4fde799f57_144.value = value_210
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            value_211 = local_t2p_l899_4fde799f57_144.get()
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = _Cell(value_211)
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_212)
                                                                            if value_213:
                                                                                with _roots.heap.statement_context:
                                                                                    value_214 = local_t2p_l894_2801a66eb1_88.get()
                                                                                    _stmt_stack[-1].append(value_214)
                                                                                    value_215 = _Cell(value_214)
                                                                                    _stmt_stack[-1].append(value_215)
                                                                                    value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                                                                                    _stmt_stack[-1].append(value_216)
                                                                                    value_217 = _Cell(value_216)
                                                                                    _stmt_stack[-1].append(value_217)
                                                                                    value_218 = _Cell("constructor")
                                                                                    _stmt_stack[-1].append(value_218)
                                                                                    value_219 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_217, value_218)
                                                                                    _stmt_stack[-1].append(value_219)
                                                                                    local_t2p_l899_4fde799f57_144.value = value_219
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
                                                            value_220 = local_t2p_l899_4fde799f57_144.get()
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = value_220
                                                        value_222 = _Cell(value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_222)
                                                        if value_223:
                                                            with _roots.heap.statement_context:
                                                                value_224 = local_t2p_l894_2801a66eb1_88.get()
                                                                _stmt_stack[-1].append(value_224)
                                                                value_225 = _Cell(value_224)
                                                                _stmt_stack[-1].append(value_225)
                                                                value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225)
                                                                _stmt_stack[-1].append(value_226)
                                                                value_227 = _Cell(value_226)
                                                                _stmt_stack[-1].append(value_227)
                                                                value_228 = _Cell("constructor")
                                                                _stmt_stack[-1].append(value_228)
                                                                value_229 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_227, value_228)
                                                                _stmt_stack[-1].append(value_229)
                                                                value_230 = _Cell(value_229)
                                                                _stmt_stack[-1].append(value_230)
                                                                value_231 = _Cell("name")
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_230, value_231)
                                                                _stmt_stack[-1].append(value_232)
                                                                raise _Return(value_232)
                                                        else:
                                                            pass
                                        value_85()
                                    else:
                                        pass
                            except _Thrown as value_24:
                                if value_24.type_key == "_exception_46d8500d62224b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l904_e7b9d7ae21_232 = _roots.bind(_Cell(value_24.value))
                                else:
                                    raise
                        except BaseException as value_24:
                            value_23 = value_24
                        if not isinstance(value_23, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_23):
                                    pass
                            except BaseException as value_24:
                                value_23 = value_24
                        if value_23 is not None:
                            raise value_23
            _stmt_stack.append([])
            try:
                value_234 = local_t2p_l887_cde8f3ad78_7
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235)
                _stmt_stack[-1].append(value_236)
                raise _Return(value_236)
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
                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_237)
                raise _Return(value_237)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e76195798e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e76195798e(state, local_t2p_l961_2d46d8b4ae_0, local_t2p_l962_0bd80b9ec5_1, local_t2p_l963_56f6105e34_2, local_t2p_l964_7a71a6f838_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e76195798e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e76195798e, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e76195798e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e76195798e = True
    with state._heap.frame(state, (local_t2p_l961_2d46d8b4ae_0, local_t2p_l962_0bd80b9ec5_1, local_t2p_l963_56f6105e34_2, local_t2p_l964_7a71a6f838_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("binaryString")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l965_1be1a4cd78_7 = _roots.bind(_Cell(value_7))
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
                value_9 = local_t2p_l965_1be1a4cd78_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = ""
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_13)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("i")
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(True)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l966_8e3c83d514_17 = _roots.bind(_Cell(value_17))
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
                        value_19 = local_t2p_l966_8e3c83d514_17.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = 0.0
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_23)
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
                        value_25 = local_t2p_l966_8e3c83d514_17.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l966_8e3c83d514_17.value = value_27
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
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l966_8e3c83d514_17.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l964_7a71a6f838_3.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("length")
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("Lt")
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_31, value_36, value_37)
                                value_39 = value_38
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                                value_43 = value_42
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
                            if not value_43:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_44():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_45 = local_t2p_l965_1be1a4cd78_7.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = _Cell(value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = _Cell("binaryString")
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_46, value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    local_t2p_l967_d5ebaad8cd_48 = value_48
                                                    _roots.scopes[-1].append(local_t2p_l967_d5ebaad8cd_48)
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
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l967_d5ebaad8cd_48
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_52 = _Cell("String")
                                                                _stmt_stack[-1].append(value_52)
                                                                value_53 = _Cell(True)
                                                                _stmt_stack[-1].append(value_53)
                                                                value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_52, value_53)
                                                                _stmt_stack[-1].append(value_54)
                                                                local_t2p_l968_65a52202e9_54 = value_54
                                                                _roots.scopes[-1].append(local_t2p_l968_65a52202e9_54)
                                                            with _roots.heap.statement_context:
                                                                value_56 = local_t2p_l968_65a52202e9_54
                                                                value_57 = _Cell(value_56)
                                                                _stmt_stack[-1].append(value_57)
                                                                value_58 = "fromCharCode"
                                                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                                                _stmt_stack[-1].append(value_59)
                                                                value_60 = _Cell(value_59)
                                                                _stmt_stack[-1].append(value_60)
                                                                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                                                                _stmt_stack[-1].append(value_61)
                                                                local_t2p_l969_1e297a988f_61 = value_61
                                                                _roots.scopes[-1].append(local_t2p_l969_1e297a988f_61)
                                                            with _roots.heap.statement_context:
                                                                value_63 = local_t2p_l968_65a52202e9_54
                                                                value_64 = _Cell(value_63)
                                                                _stmt_stack[-1].append(value_64)
                                                                value_65 = local_t2p_l969_1e297a988f_61
                                                                value_66 = _Cell(value_65)
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                                                                _stmt_stack[-1].append(value_67)
                                                                local_t2p_l970_28eefd140d_67 = value_67
                                                                _roots.scopes[-1].append(local_t2p_l970_28eefd140d_67)
                                                            value_69 = local_t2p_l970_28eefd140d_67
                                                            value_70 = _Cell(value_69)
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = local_t2p_l968_65a52202e9_54
                                                            value_72 = _Cell(value_71)
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = local_t2p_l969_1e297a988f_61
                                                            value_74 = _Cell(value_73)
                                                            _stmt_stack[-1].append(value_74)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_75 = local_t2p_l964_7a71a6f838_3.get()
                                                                    _stmt_stack[-1].append(value_75)
                                                                    value_76 = _Cell(value_75)
                                                                    _stmt_stack[-1].append(value_76)
                                                                    value_77 = local_t2p_l966_8e3c83d514_17.get()
                                                                    _stmt_stack[-1].append(value_77)
                                                                    value_78 = _Cell(value_77)
                                                                    _stmt_stack[-1].append(value_78)
                                                                    value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                                                                    _stmt_stack[-1].append(value_79)
                                                                    value_80 = _Cell(value_79)
                                                                    _stmt_stack[-1].append(value_80)
                                                                    value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_76, value_80)
                                                                    _stmt_stack[-1].append(value_81)
                                                                    value_82 = _Cell(value_81)
                                                                    _stmt_stack[-1].append(value_82)
                                                                    value_83 = _roots.keep(_Vector([value_82], 1))
                                                                    local_t2p_l971_7d5ffef7e2_83 = _roots.bind(_Cell(value_83))
                                                                value_85 = _roots.keep(local_t2p_l971_7d5ffef7e2_83)
                                                                value_86 = value_85
                                                            value_87 = _Cell(value_86)
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = value_88
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_51, value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        local_t2p_l972_aad8dd7193_91 = value_91
                                                        _roots.scopes[-1].append(local_t2p_l972_aad8dd7193_91)
                                                    with _roots.heap.statement_context:
                                                        value_93 = local_t2p_l965_1be1a4cd78_7.get()
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = _Cell(value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = local_t2p_l972_aad8dd7193_91
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_94, value_96)
                                                    value_98 = local_t2p_l972_aad8dd7193_91
                                                    value_99 = value_98
                                                value_100 = _roots.keep(value_99)
                                            return value_100
                                        value_101 = _roots.keep(value_44())
                                        value_102 = value_101
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l966_8e3c83d514_17.get()
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_104)
                                    _stmt_stack[-1].append(value_105)
                                    local_t2p_l966_8e3c83d514_17.value = value_105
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
                                            value_106 = local_t2p_l966_8e3c83d514_17.get()
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell("i")
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_107, value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = _Cell(value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_110)
                                            _stmt_stack[-1].append(value_111)
                                            local_t2p_l973_88efa1536a_111 = value_111
                                            _roots.scopes[-1].append(local_t2p_l973_88efa1536a_111)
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
                                            value_113 = local_t2p_l973_88efa1536a_111
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_114, value_115)
                                            _stmt_stack[-1].append(value_116)
                                            local_t2p_l974_6c445a6902_116 = value_116
                                            _roots.scopes[-1].append(local_t2p_l974_6c445a6902_116)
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
                                            value_118 = local_t2p_l966_8e3c83d514_17.get()
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = local_t2p_l974_6c445a6902_116
                                            value_121 = _Cell(value_120)
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_119, value_121)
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
                                        value_123 = local_t2p_l973_88efa1536a_111
                                        value_124 = value_123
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
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                value_125 = _Cell("btoa")
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(True)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_125, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_131 = local_t2p_l965_1be1a4cd78_7.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _roots.keep(_Vector([value_134], 1))
                        local_t2p_l975_343ca477a0_135 = _roots.bind(_Cell(value_135))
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
                    value_137 = _roots.keep(local_t2p_l975_343ca477a0_135)
                    value_138 = value_137
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell("btoa")
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(True)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_128, value_130, value_139, value_140, value_141)
                _stmt_stack[-1].append(value_142)
                _roots.operands[0].append(value_142)
                return value_142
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
                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_143)
                return value_143
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd51d27a3b = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd51d27a3b(state, local_t2p_l1108_afe448de57_0, local_t2p_l1109_d7d3661532_1, local_t2p_l1110_fb1984120f_2, local_t2p_l1111_d7942d751b_3, local_t2p_l1112_37cf3d75dc_4, local_t2p_l1113_b2a2107126_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd51d27a3b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd51d27a3b, unit_3d0c4d3b503e, unit_4412a4f85fff, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d0e6c0871e2b, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd51d27a3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd51d27a3b = True
    with state._heap.frame(state, (local_t2p_l1108_afe448de57_0, local_t2p_l1109_d7d3661532_1, local_t2p_l1110_fb1984120f_2, local_t2p_l1111_d7942d751b_3, local_t2p_l1112_37cf3d75dc_4, local_t2p_l1113_b2a2107126_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l1114_b0fac9944d_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1114_b0fac9944d_9)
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
                        value_11 = local_t2p_l1114_b0fac9944d_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "defineProperty"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1115_dbd1b89ee8_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1115_dbd1b89ee8_16)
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
                        value_18 = local_t2p_l1114_b0fac9944d_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1115_dbd1b89ee8_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1116_2736728410_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1116_2736728410_22)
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
                    value_24 = local_t2p_l1116_2736728410_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1114_b0fac9944d_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1115_dbd1b89ee8_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l1111_d7942d751b_3.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l1112_37cf3d75dc_4.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_34)
                                    local_t2p_l1117_af23be2dfd_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l1117_af23be2dfd_34)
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
                                    value_36 = local_t2p_l1117_af23be2dfd_34
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("configurable")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = True
                                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_37, value_38, value_41)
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
                                    value_43 = local_t2p_l1117_af23be2dfd_34
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("get")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("get")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("get() {\n            // vitest's spyOn calls a prototype getter bare to find the function it wraps, so a nullish receiver answers the raw method\n            return this == null ? fn : own(this, key, fn.bind(this));\n        }")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(False)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(True)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l1112_37cf3d75dc_4.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l1113_b2a2107126_5.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    def value_55(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_24103c60f1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_56 = capture0.get()
                                            value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                                            value_58 = _Cell(value_57)
                                            value_59 = capture1.get()
                                            value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                                            value_61 = _Cell(value_60)
                                            return value_55(value_58, value_61)
                                        return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_24103c60f1, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_24103c60f1), (state, capture0, capture1,))
                                    value_62 = _roots.keep(value_55(value_52, value_54))
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_46, value_47, value_48, value_49, value_50, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_44, value_45, value_65)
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
                                    value_67 = local_t2p_l1117_af23be2dfd_34
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("set")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("set")
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell("set(value) {\n            own(this, key, value);\n        }")
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(True)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l1112_37cf3d75dc_4.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    def value_77(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_ef2d4f0577(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_78 = capture0.get()
                                            value_79 = _storage._copy_e18b50ad06c684(value_78, True)
                                            value_80 = _Cell(value_79)
                                            return value_77(value_80)
                                        return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_ef2d4f0577, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_ef2d4f0577), (state, capture0,))
                                    value_81 = _roots.keep(value_77(value_76))
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_70, value_71, value_72, value_73, value_74, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_68, value_69, value_84)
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
                                value_86 = local_t2p_l1117_af23be2dfd_34
                                value_87 = value_86
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _roots.keep(_Vector([value_31, value_33, value_88], 3))
                            local_t2p_l1118_aebb9bd0d5_89 = _roots.bind(_Cell(value_89))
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
                        value_91 = _roots.keep(local_t2p_l1118_aebb9bd0d5_89)
                        value_92 = value_91
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = value_94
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
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_96)
                return value_96
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_976e8b77ef(state, local_t2p_l1196_a0afc2fcaa_0, local_t2p_l1197_7d28133d04_1, local_t2p_l1198_5d4ea10ee2_2, local_t2p_l1199_490996e109_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_976e8b77ef"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l1199_490996e109_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1196_a0afc2fcaa_0, local_t2p_l1197_7d28133d04_1, local_t2p_l1198_5d4ea10ee2_2, local_t2p_l1199_490996e109_3, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c = False
def fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c(state, local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1, local_t2p_l1294_54ab7f0ac5_2, local_t2p_l1295_bfe53dcffb_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c, unit_a4969f2b5aad, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c = True
    with state._heap.frame(state, (local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1, local_t2p_l1294_54ab7f0ac5_2, local_t2p_l1295_bfe53dcffb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1292_b7f473c893_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1293_d1227a5353_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1294_54ab7f0ac5_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1295_bfe53dcffb_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9(state, value_6, value_8, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f7e815e187 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f7e815e187(state, local_t2p_l1368_9f37d3b063_0, local_t2p_l1369_e6ab000651_1, local_t2p_l1370_e51ccdc48c_2, local_t2p_l1371_3aa010e72e_3, local_t2p_l1372_b4130465be_4, local_t2p_l1373_3dd7f02064_5, local_t2p_l1374_66dc219c2c_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f7e815e187"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7e815e187, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7e815e187:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7e815e187 = True
    with state._heap.frame(state, (local_t2p_l1368_9f37d3b063_0, local_t2p_l1369_e6ab000651_1, local_t2p_l1370_e51ccdc48c_2, local_t2p_l1371_3aa010e72e_3, local_t2p_l1372_b4130465be_4, local_t2p_l1373_3dd7f02064_5, local_t2p_l1374_66dc219c2c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1368_9f37d3b063_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1369_e6ab000651_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1370_e51ccdc48c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1374_66dc219c2c_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1371_3aa010e72e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1372_b4130465be_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_53442a220c(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_220e69fef5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_220e69fef5(state, local_t2p_l1414_bb53569d08_0, local_t2p_l1415_7f79b0c548_1, local_t2p_l1416_b1b9360b0e_2, local_t2p_l1417_99a0287a9e_3, local_t2p_l1418_902e7ed3e9_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_220e69fef5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_220e69fef5, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_220e69fef5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_220e69fef5 = True
    with state._heap.frame(state, (local_t2p_l1414_bb53569d08_0, local_t2p_l1415_7f79b0c548_1, local_t2p_l1416_b1b9360b0e_2, local_t2p_l1417_99a0287a9e_3, local_t2p_l1418_902e7ed3e9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("resolvedObj")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1419_3bca362783_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1419_3bca362783_8)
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
                value_10 = local_t2p_l1419_3bca362783_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1420_5cc24457d0_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1420_5cc24457d0_12)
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
                    value_14 = local_t2p_l1420_5cc24457d0_12
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_16)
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
                        value_18 = _Cell("i")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(True)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1421_7a7f85c6ff_20 = _roots.bind(_Cell(value_20))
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
                        value_22 = local_t2p_l1421_7a7f85c6ff_20.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = 0.0
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_26)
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
                        value_28 = local_t2p_l1421_7a7f85c6ff_20.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l1421_7a7f85c6ff_20.value = value_30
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
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l1421_7a7f85c6ff_20.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l1414_bb53569d08_0.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell("length")
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("Lt")
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_34, value_41, value_42)
                                value_44 = value_43
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                                value_48 = value_47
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
                            if not value_48:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_49 = local_t2p_l1419_3bca362783_8
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                                            _stmt_stack[-1].append(value_51)
                                            local_t2p_l1422_0c1ef68a4a_51 = _roots.bind(_Cell(value_51))
                                        with _roots.heap.statement_context:
                                            value_53 = local_t2p_l1414_bb53569d08_0.get()
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = local_t2p_l1421_7a7f85c6ff_20.get()
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_56, value_60)
                                            _stmt_stack[-1].append(value_61)
                                            local_t2p_l1423_b61c97da51_61 = _roots.bind(_Cell(value_61))
                                        def value_63():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_64 = local_t2p_l1418_902e7ed3e9_4.get()
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _Cell(value_64)
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = local_t2p_l1421_7a7f85c6ff_20.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = _Cell(value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_65, value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    local_t2p_l1424_668479c746_70 = value_70
                                                    _roots.scopes[-1].append(local_t2p_l1424_668479c746_70)
                                                with _roots.heap.statement_context:
                                                    value_72 = local_t2p_l1422_0c1ef68a4a_51.get()
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = local_t2p_l1423_b61c97da51_61.get()
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = _Cell(value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = local_t2p_l1424_668479c746_70
                                                    value_77 = _Cell(value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = _Cell(True)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_73, value_75, value_77, value_78)
                                                value_80 = local_t2p_l1424_668479c746_70
                                                value_81 = value_80
                                            return value_81
                                        value_82 = _roots.keep(value_63())
                                        value_83 = value_82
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
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l1421_7a7f85c6ff_20.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    local_t2p_l1421_7a7f85c6ff_20.value = value_86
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
                                        with _roots.heap.statement_context:
                                            value_87 = local_t2p_l1421_7a7f85c6ff_20.get()
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell("i")
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_88, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_91)
                                            _stmt_stack[-1].append(value_92)
                                            local_t2p_l1425_1dcc05f7da_92 = value_92
                                            _roots.scopes[-1].append(local_t2p_l1425_1dcc05f7da_92)
                                        with _roots.heap.statement_context:
                                            value_94 = local_t2p_l1425_1dcc05f7da_92
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_95, value_96)
                                            _stmt_stack[-1].append(value_97)
                                            local_t2p_l1426_ff7fc8d328_97 = value_97
                                            _roots.scopes[-1].append(local_t2p_l1426_ff7fc8d328_97)
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l1421_7a7f85c6ff_20.get()
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = local_t2p_l1426_ff7fc8d328_97
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_100, value_102)
                                        value_104 = local_t2p_l1425_1dcc05f7da_92
                                        value_105 = value_104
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
                                continue
                            except _Break:
                                break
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
            _stmt_stack.append([])
            try:
                value_106 = local_t2p_l1419_3bca362783_8
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                _stmt_stack[-1].append(value_108)
                _roots.operands[0].append(value_108)
                return value_108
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
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_109)
                return value_109
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7dc68dcb09 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7dc68dcb09(state, local_t2p_l1469_c888454b4f_0, local_t2p_l1470_f9526dd42e_1, local_t2p_l1471_c1b24d0379_2, local_t2p_l1472_3e9a4efca9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7dc68dcb09"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dc68dcb09, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dc68dcb09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dc68dcb09 = True
    with state._heap.frame(state, (local_t2p_l1469_c888454b4f_0, local_t2p_l1470_f9526dd42e_1, local_t2p_l1471_c1b24d0379_2, local_t2p_l1472_3e9a4efca9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1473_33b15d7068_7 = _roots.bind(_Cell(value_7))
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
                value_9 = local_t2p_l1473_33b15d7068_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1472_3e9a4efca9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_16)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1473_33b15d7068_7.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1474_7692a397d6_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1474_7692a397d6_20)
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
                        local_t2p_l1475_3ec11760ae_21 = 9
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_23 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l1475_3ec11760ae_21
                                    value_26 = value_25 == 9
                                    value_27 = value_26
                                    if value_26:
                                        value_28 = local_t2p_l1474_7692a397d6_20
                                        value_29 = "undefined"
                                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _storage._equal_e18b50ad06c684(value_28, value_30)
                                        value_27 = value_31
                                    if value_27:
                                        def value_32():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            try:
                                                local_t2p_l1475_3ec11760ae_21 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_32()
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
                                    value_33 = local_t2p_l1475_3ec11760ae_21
                                    value_34 = value_33 == 9
                                    value_35 = value_34
                                    if value_34:
                                        value_36 = local_t2p_l1474_7692a397d6_20
                                        value_37 = "string"
                                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _storage._equal_e18b50ad06c684(value_36, value_38)
                                        value_35 = value_39
                                    if value_35:
                                        def value_40():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            try:
                                                local_t2p_l1475_3ec11760ae_21 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_40()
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
                                    value_41 = local_t2p_l1475_3ec11760ae_21
                                    value_42 = value_41 == 9
                                    value_43 = value_42
                                    if value_42:
                                        value_44 = local_t2p_l1474_7692a397d6_20
                                        value_45 = "number"
                                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _storage._equal_e18b50ad06c684(value_44, value_46)
                                        value_43 = value_47
                                    if value_43:
                                        def value_48():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            try:
                                                local_t2p_l1475_3ec11760ae_21 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_48()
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
                                    value_49 = local_t2p_l1475_3ec11760ae_21
                                    value_50 = value_49 == 9
                                    value_51 = value_50
                                    if value_50:
                                        value_52 = local_t2p_l1474_7692a397d6_20
                                        value_53 = "boolean"
                                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _storage._equal_e18b50ad06c684(value_52, value_54)
                                        value_51 = value_55
                                    if value_51:
                                        def value_56():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            try:
                                                local_t2p_l1475_3ec11760ae_21 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_56()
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
                                    value_57 = local_t2p_l1475_3ec11760ae_21
                                    value_58 = value_57 == 9
                                    value_59 = value_58
                                    if value_58:
                                        value_60 = local_t2p_l1474_7692a397d6_20
                                        value_61 = "function"
                                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _storage._equal_e18b50ad06c684(value_60, value_62)
                                        value_59 = value_63
                                    if value_59:
                                        def value_64():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            try:
                                                local_t2p_l1475_3ec11760ae_21 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_64()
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
                                    value_65 = local_t2p_l1475_3ec11760ae_21
                                    value_66 = value_65 == 9
                                    value_67 = value_66
                                    if value_66:
                                        value_68 = local_t2p_l1474_7692a397d6_20
                                        value_69 = "bigint"
                                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = _storage._equal_e18b50ad06c684(value_68, value_70)
                                        value_67 = value_71
                                    if value_67:
                                        def value_72():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            try:
                                                local_t2p_l1475_3ec11760ae_21 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_72()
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
                                    value_73 = local_t2p_l1475_3ec11760ae_21
                                    value_74 = value_73 == 9
                                    value_75 = value_74
                                    if value_74:
                                        value_76 = local_t2p_l1474_7692a397d6_20
                                        value_77 = "symbol"
                                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _storage._equal_e18b50ad06c684(value_76, value_78)
                                        value_75 = value_79
                                    if value_75:
                                        def value_80():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            try:
                                                local_t2p_l1475_3ec11760ae_21 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_80()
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
                                    value_81 = local_t2p_l1475_3ec11760ae_21
                                    value_82 = value_81 == 9
                                    value_83 = value_82
                                    if value_82:
                                        value_84 = local_t2p_l1474_7692a397d6_20
                                        value_85 = "object"
                                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _storage._equal_e18b50ad06c684(value_84, value_86)
                                        value_83 = value_87
                                    if value_83:
                                        def value_88():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            try:
                                                local_t2p_l1475_3ec11760ae_21 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_88()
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
                                    value_89 = local_t2p_l1475_3ec11760ae_21
                                    value_90 = value_89 == 9
                                    if value_90:
                                        def value_91():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            try:
                                                local_t2p_l1475_3ec11760ae_21 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_91()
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
                                    value_92 = local_t2p_l1475_3ec11760ae_21
                                    value_93 = value_92 <= 0
                                    if value_93:
                                        def value_94():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            _stmt_stack.append([])
                                            try:
                                                value_95 = "undefined"
                                                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                                _stmt_stack[-1].append(value_96)
                                                raise _Return(value_96)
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
                                        value_94()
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
                                    value_97 = local_t2p_l1475_3ec11760ae_21
                                    value_98 = value_97 <= 1
                                    if value_98:
                                        def value_99():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            _stmt_stack.append([])
                                            try:
                                                value_100 = "string"
                                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                                                _stmt_stack[-1].append(value_101)
                                                raise _Return(value_101)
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
                                        value_99()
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
                                with _roots.heap.statement_context:
                                    value_102 = local_t2p_l1475_3ec11760ae_21
                                    value_103 = value_102 <= 2
                                    if value_103:
                                        def value_104():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_105 = _Cell("Number")
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(True)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_105, value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        local_t2p_l1476_18da7eec56_107 = value_107
                                                        _roots.scopes[-1].append(local_t2p_l1476_18da7eec56_107)
                                                    with _roots.heap.statement_context:
                                                        value_109 = local_t2p_l1476_18da7eec56_107
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = "isNaN"
                                                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_110, value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        local_t2p_l1477_e6f7eae089_114 = value_114
                                                        _roots.scopes[-1].append(local_t2p_l1477_e6f7eae089_114)
                                                    with _roots.heap.statement_context:
                                                        value_116 = local_t2p_l1476_18da7eec56_107
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = local_t2p_l1477_e6f7eae089_114
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_117, value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        local_t2p_l1478_9de4f182bf_120 = value_120
                                                        _roots.scopes[-1].append(local_t2p_l1478_9de4f182bf_120)
                                                    value_122 = local_t2p_l1478_9de4f182bf_120
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = local_t2p_l1476_18da7eec56_107
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = local_t2p_l1477_e6f7eae089_114
                                                    value_127 = _Cell(value_126)
                                                    _stmt_stack[-1].append(value_127)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_128 = local_t2p_l1472_3e9a4efca9_3.get()
                                                            value_129 = _Cell(value_128)
                                                            value_130 = _Vector([value_129], 1)
                                                            local_t2p_l1479_a540d97b25_130 = _roots.bind(_Cell(value_130))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_132 = _roots.keep(local_t2p_l1479_a540d97b25_130)
                                                        value_133 = value_132
                                                    value_134 = _Cell(value_133)
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_123, value_125, value_127, value_134)
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = value_135
                                                value_137 = _Cell(value_136)
                                                _stmt_stack[-1].append(value_137)
                                                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                                                if value_138:
                                                    value_140 = "nan"
                                                    value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                                                    _stmt_stack[-1].append(value_141)
                                                    value_139 = value_141
                                                else:
                                                    value_142 = "number"
                                                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                                                    _stmt_stack[-1].append(value_143)
                                                    value_139 = value_143
                                                raise _Return(value_139)
                                        value_104()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_144 = local_t2p_l1475_3ec11760ae_21
                                    value_145 = value_144 <= 3
                                    if value_145:
                                        def value_146():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            _stmt_stack.append([])
                                            try:
                                                value_147 = "boolean"
                                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                                                _stmt_stack[-1].append(value_148)
                                                raise _Return(value_148)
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
                                        value_146()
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
                                    value_149 = local_t2p_l1475_3ec11760ae_21
                                    value_150 = value_149 <= 4
                                    if value_150:
                                        def value_151():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            _stmt_stack.append([])
                                            try:
                                                value_152 = "function"
                                                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                                                _stmt_stack[-1].append(value_153)
                                                raise _Return(value_153)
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
                                        value_151()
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
                                    value_154 = local_t2p_l1475_3ec11760ae_21
                                    value_155 = value_154 <= 5
                                    if value_155:
                                        def value_156():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            _stmt_stack.append([])
                                            try:
                                                value_157 = "bigint"
                                                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                                _stmt_stack[-1].append(value_158)
                                                raise _Return(value_158)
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
                                        value_156()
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
                                    value_159 = local_t2p_l1475_3ec11760ae_21
                                    value_160 = value_159 <= 6
                                    if value_160:
                                        def value_161():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            _stmt_stack.append([])
                                            try:
                                                value_162 = "symbol"
                                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                                _stmt_stack[-1].append(value_163)
                                                raise _Return(value_163)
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
                                        value_161()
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
                                with _roots.heap.statement_context:
                                    value_164 = local_t2p_l1475_3ec11760ae_21
                                    value_165 = value_164 <= 7
                                    if value_165:
                                        def value_166():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_167 = _Cell("Array")
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = _Cell(True)
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_167, value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        local_t2p_l1480_981f205935_169 = value_169
                                                        _roots.scopes[-1].append(local_t2p_l1480_981f205935_169)
                                                    with _roots.heap.statement_context:
                                                        value_171 = local_t2p_l1480_981f205935_169
                                                        value_172 = _Cell(value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = "isArray"
                                                        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = _Cell(value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_172, value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        local_t2p_l1481_4fb054f1df_176 = value_176
                                                        _roots.scopes[-1].append(local_t2p_l1481_4fb054f1df_176)
                                                    with _roots.heap.statement_context:
                                                        value_178 = local_t2p_l1480_981f205935_169
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = local_t2p_l1481_4fb054f1df_176
                                                        value_181 = _Cell(value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_179, value_181)
                                                        _stmt_stack[-1].append(value_182)
                                                        local_t2p_l1482_aa6db7a8dd_182 = value_182
                                                        _roots.scopes[-1].append(local_t2p_l1482_aa6db7a8dd_182)
                                                    value_184 = local_t2p_l1482_aa6db7a8dd_182
                                                    value_185 = _Cell(value_184)
                                                    _stmt_stack[-1].append(value_185)
                                                    value_186 = local_t2p_l1480_981f205935_169
                                                    value_187 = _Cell(value_186)
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = local_t2p_l1481_4fb054f1df_176
                                                    value_189 = _Cell(value_188)
                                                    _stmt_stack[-1].append(value_189)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_190 = local_t2p_l1472_3e9a4efca9_3.get()
                                                            value_191 = _Cell(value_190)
                                                            value_192 = _Vector([value_191], 1)
                                                            local_t2p_l1483_6c868bb847_192 = _roots.bind(_Cell(value_192))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_194 = _roots.keep(local_t2p_l1483_6c868bb847_192)
                                                        value_195 = value_194
                                                    value_196 = _Cell(value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_185, value_187, value_189, value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = value_197
                                                value_199 = _Cell(value_198)
                                                _stmt_stack[-1].append(value_199)
                                                value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_199)
                                                if value_200:
                                                    with _roots.heap.statement_context:
                                                        value_201 = "array"
                                                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                                                        _stmt_stack[-1].append(value_202)
                                                        raise _Return(value_202)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_203 = local_t2p_l1472_3e9a4efca9_3.get()
                                                _stmt_stack[-1].append(value_203)
                                                value_204 = _Cell(value_203)
                                                _stmt_stack[-1].append(value_204)
                                                value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_205)
                                                value_206 = _Cell(value_205)
                                                _stmt_stack[-1].append(value_206)
                                                value_207 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_204, value_206)
                                                value_208 = value_207
                                                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_208,))
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = _Cell(value_209)
                                                _stmt_stack[-1].append(value_210)
                                                value_211 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_210)
                                                if value_211:
                                                    with _roots.heap.statement_context:
                                                        value_212 = "null"
                                                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                                                        _stmt_stack[-1].append(value_213)
                                                        raise _Return(value_213)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_214 = local_t2p_l1472_3e9a4efca9_3.get()
                                                        _stmt_stack[-1].append(value_214)
                                                        value_215 = _Cell(value_214)
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = _Cell("then")
                                                        _stmt_stack[-1].append(value_216)
                                                        value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_215, value_216)
                                                        _stmt_stack[-1].append(value_217)
                                                        local_t2p_l1484_3f2dd37de8_217 = _roots.bind(_Cell(value_217))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_219 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_219:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_220 = local_t2p_l1484_3f2dd37de8_217.get()
                                                                    _stmt_stack[-1].append(value_220)
                                                                    value_221 = _Cell(value_220)
                                                                    _stmt_stack[-1].append(value_221)
                                                                    value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_221)
                                                                    if value_222:
                                                                        with _roots.heap.statement_context:
                                                                            value_223 = local_t2p_l1472_3e9a4efca9_3.get()
                                                                            _stmt_stack[-1].append(value_223)
                                                                            value_224 = _Cell(value_223)
                                                                            _stmt_stack[-1].append(value_224)
                                                                            value_225 = _Cell("then")
                                                                            _stmt_stack[-1].append(value_225)
                                                                            value_226 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_224, value_225)
                                                                            _stmt_stack[-1].append(value_226)
                                                                            value_227 = _Cell(value_226)
                                                                            _stmt_stack[-1].append(value_227)
                                                                            value_228 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_227)
                                                                            value_229 = value_228
                                                                            value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_229,))
                                                                            _stmt_stack[-1].append(value_230)
                                                                            value_231 = _Cell(value_230)
                                                                            _stmt_stack[-1].append(value_231)
                                                                            value_232 = "function"
                                                                            value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                                                                            _stmt_stack[-1].append(value_233)
                                                                            value_234 = _Cell(value_233)
                                                                            _stmt_stack[-1].append(value_234)
                                                                            value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_231, value_234)
                                                                            value_236 = value_235
                                                                            value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_236,))
                                                                            _stmt_stack[-1].append(value_237)
                                                                            local_t2p_l1484_3f2dd37de8_217.value = value_237
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_238 = local_t2p_l1484_3f2dd37de8_217.get()
                                                                    _stmt_stack[-1].append(value_238)
                                                                    value_239 = _Cell(value_238)
                                                                    _stmt_stack[-1].append(value_239)
                                                                    value_240 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_239)
                                                                    if value_240:
                                                                        with _roots.heap.statement_context:
                                                                            value_241 = local_t2p_l1472_3e9a4efca9_3.get()
                                                                            _stmt_stack[-1].append(value_241)
                                                                            value_242 = _Cell(value_241)
                                                                            _stmt_stack[-1].append(value_242)
                                                                            value_243 = _Cell("catch")
                                                                            _stmt_stack[-1].append(value_243)
                                                                            value_244 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_242, value_243)
                                                                            _stmt_stack[-1].append(value_244)
                                                                            local_t2p_l1484_3f2dd37de8_217.value = value_244
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_245 = local_t2p_l1484_3f2dd37de8_217.get()
                                                                    _stmt_stack[-1].append(value_245)
                                                                    value_246 = _Cell(value_245)
                                                                    _stmt_stack[-1].append(value_246)
                                                                    value_247 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_246)
                                                                    if value_247:
                                                                        with _roots.heap.statement_context:
                                                                            value_248 = local_t2p_l1472_3e9a4efca9_3.get()
                                                                            _stmt_stack[-1].append(value_248)
                                                                            value_249 = _Cell(value_248)
                                                                            _stmt_stack[-1].append(value_249)
                                                                            value_250 = _Cell("catch")
                                                                            _stmt_stack[-1].append(value_250)
                                                                            value_251 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_249, value_250)
                                                                            _stmt_stack[-1].append(value_251)
                                                                            value_252 = _Cell(value_251)
                                                                            _stmt_stack[-1].append(value_252)
                                                                            value_253 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_252)
                                                                            value_254 = value_253
                                                                            value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
                                                                            _stmt_stack[-1].append(value_255)
                                                                            value_256 = _Cell(value_255)
                                                                            _stmt_stack[-1].append(value_256)
                                                                            value_257 = "function"
                                                                            value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
                                                                            _stmt_stack[-1].append(value_258)
                                                                            value_259 = _Cell(value_258)
                                                                            _stmt_stack[-1].append(value_259)
                                                                            value_260 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_256, value_259)
                                                                            value_261 = value_260
                                                                            value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_261,))
                                                                            _stmt_stack[-1].append(value_262)
                                                                            local_t2p_l1484_3f2dd37de8_217.value = value_262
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
                                                    value_263 = local_t2p_l1484_3f2dd37de8_217.get()
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = value_263
                                                value_265 = _Cell(value_264)
                                                _stmt_stack[-1].append(value_265)
                                                value_266 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_265)
                                                if value_266:
                                                    with _roots.heap.statement_context:
                                                        value_267 = "promise"
                                                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                                                        _stmt_stack[-1].append(value_268)
                                                        raise _Return(value_268)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_269 = _Cell("Map")
                                                        _stmt_stack[-1].append(value_269)
                                                        value_270 = _Cell(True)
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_269, value_270)
                                                        value_272 = value_271
                                                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = _Cell(value_273)
                                                        _stmt_stack[-1].append(value_274)
                                                        value_275 = "undefined"
                                                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = _Cell(value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        value_278 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_274, value_277)
                                                        value_279 = not (value_278)
                                                        value_280 = value_279
                                                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_280,))
                                                        _stmt_stack[-1].append(value_281)
                                                        local_t2p_l1485_573a8904c7_281 = value_281
                                                        _roots.scopes[-1].append(local_t2p_l1485_573a8904c7_281)
                                                    value_283 = local_t2p_l1485_573a8904c7_281
                                                    value_284 = _Cell(value_283)
                                                    _stmt_stack[-1].append(value_284)
                                                    value_285 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_284)
                                                    if value_285:
                                                        value_287 = local_t2p_l1472_3e9a4efca9_3.get()
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = _Cell(value_287)
                                                        _stmt_stack[-1].append(value_288)
                                                        value_289 = _Cell("Map")
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = _Cell(True)
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_289, value_290)
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = _Cell(value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_288, value_292)
                                                        value_294 = value_293
                                                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_294,))
                                                        _stmt_stack[-1].append(value_295)
                                                        value_286 = value_295
                                                    else:
                                                        value_296 = local_t2p_l1485_573a8904c7_281
                                                        value_286 = value_296
                                                    value_297 = _roots.keep(value_286)
                                                value_298 = _Cell(value_297)
                                                _stmt_stack[-1].append(value_298)
                                                value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_298)
                                                if value_299:
                                                    with _roots.heap.statement_context:
                                                        value_300 = "map"
                                                        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_300,))
                                                        _stmt_stack[-1].append(value_301)
                                                        raise _Return(value_301)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_302 = _Cell("Set")
                                                        _stmt_stack[-1].append(value_302)
                                                        value_303 = _Cell(True)
                                                        _stmt_stack[-1].append(value_303)
                                                        value_304 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_302, value_303)
                                                        value_305 = value_304
                                                        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
                                                        _stmt_stack[-1].append(value_306)
                                                        value_307 = _Cell(value_306)
                                                        _stmt_stack[-1].append(value_307)
                                                        value_308 = "undefined"
                                                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                                                        _stmt_stack[-1].append(value_309)
                                                        value_310 = _Cell(value_309)
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_307, value_310)
                                                        value_312 = not (value_311)
                                                        value_313 = value_312
                                                        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_313,))
                                                        _stmt_stack[-1].append(value_314)
                                                        local_t2p_l1486_be99b795f5_314 = value_314
                                                        _roots.scopes[-1].append(local_t2p_l1486_be99b795f5_314)
                                                    value_316 = local_t2p_l1486_be99b795f5_314
                                                    value_317 = _Cell(value_316)
                                                    _stmt_stack[-1].append(value_317)
                                                    value_318 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_317)
                                                    if value_318:
                                                        value_320 = local_t2p_l1472_3e9a4efca9_3.get()
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = _Cell(value_320)
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = _Cell("Set")
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(True)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_322, value_323)
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_321, value_325)
                                                        value_327 = value_326
                                                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
                                                        _stmt_stack[-1].append(value_328)
                                                        value_319 = value_328
                                                    else:
                                                        value_329 = local_t2p_l1486_be99b795f5_314
                                                        value_319 = value_329
                                                    value_330 = _roots.keep(value_319)
                                                value_331 = _Cell(value_330)
                                                _stmt_stack[-1].append(value_331)
                                                value_332 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_331)
                                                if value_332:
                                                    with _roots.heap.statement_context:
                                                        value_333 = "set"
                                                        value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                                                        _stmt_stack[-1].append(value_334)
                                                        raise _Return(value_334)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_335 = _Cell("Date")
                                                        _stmt_stack[-1].append(value_335)
                                                        value_336 = _Cell(True)
                                                        _stmt_stack[-1].append(value_336)
                                                        value_337 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_335, value_336)
                                                        value_338 = value_337
                                                        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_338,))
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = _Cell(value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = "undefined"
                                                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                                                        _stmt_stack[-1].append(value_342)
                                                        value_343 = _Cell(value_342)
                                                        _stmt_stack[-1].append(value_343)
                                                        value_344 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_340, value_343)
                                                        value_345 = not (value_344)
                                                        value_346 = value_345
                                                        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_346,))
                                                        _stmt_stack[-1].append(value_347)
                                                        local_t2p_l1487_b1015d86fd_347 = value_347
                                                        _roots.scopes[-1].append(local_t2p_l1487_b1015d86fd_347)
                                                    value_349 = local_t2p_l1487_b1015d86fd_347
                                                    value_350 = _Cell(value_349)
                                                    _stmt_stack[-1].append(value_350)
                                                    value_351 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_350)
                                                    if value_351:
                                                        value_353 = local_t2p_l1472_3e9a4efca9_3.get()
                                                        _stmt_stack[-1].append(value_353)
                                                        value_354 = _Cell(value_353)
                                                        _stmt_stack[-1].append(value_354)
                                                        value_355 = _Cell("Date")
                                                        _stmt_stack[-1].append(value_355)
                                                        value_356 = _Cell(True)
                                                        _stmt_stack[-1].append(value_356)
                                                        value_357 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_355, value_356)
                                                        _stmt_stack[-1].append(value_357)
                                                        value_358 = _Cell(value_357)
                                                        _stmt_stack[-1].append(value_358)
                                                        value_359 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_354, value_358)
                                                        value_360 = value_359
                                                        value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_360,))
                                                        _stmt_stack[-1].append(value_361)
                                                        value_352 = value_361
                                                    else:
                                                        value_362 = local_t2p_l1487_b1015d86fd_347
                                                        value_352 = value_362
                                                    value_363 = _roots.keep(value_352)
                                                value_364 = _Cell(value_363)
                                                _stmt_stack[-1].append(value_364)
                                                value_365 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_364)
                                                if value_365:
                                                    with _roots.heap.statement_context:
                                                        value_366 = "date"
                                                        value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_366,))
                                                        _stmt_stack[-1].append(value_367)
                                                        raise _Return(value_367)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_368 = _Cell("File")
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(True)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_368, value_369)
                                                        value_371 = value_370
                                                        value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                                                        _stmt_stack[-1].append(value_372)
                                                        value_373 = _Cell(value_372)
                                                        _stmt_stack[-1].append(value_373)
                                                        value_374 = "undefined"
                                                        value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_374,))
                                                        _stmt_stack[-1].append(value_375)
                                                        value_376 = _Cell(value_375)
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_373, value_376)
                                                        value_378 = not (value_377)
                                                        value_379 = value_378
                                                        value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_379,))
                                                        _stmt_stack[-1].append(value_380)
                                                        local_t2p_l1488_22110936e9_380 = value_380
                                                        _roots.scopes[-1].append(local_t2p_l1488_22110936e9_380)
                                                    value_382 = local_t2p_l1488_22110936e9_380
                                                    value_383 = _Cell(value_382)
                                                    _stmt_stack[-1].append(value_383)
                                                    value_384 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_383)
                                                    if value_384:
                                                        value_386 = local_t2p_l1472_3e9a4efca9_3.get()
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = _Cell(value_386)
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = _Cell("File")
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = _Cell(True)
                                                        _stmt_stack[-1].append(value_389)
                                                        value_390 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_388, value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = _Cell(value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        value_392 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_387, value_391)
                                                        value_393 = value_392
                                                        value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_393,))
                                                        _stmt_stack[-1].append(value_394)
                                                        value_385 = value_394
                                                    else:
                                                        value_395 = local_t2p_l1488_22110936e9_380
                                                        value_385 = value_395
                                                    value_396 = _roots.keep(value_385)
                                                value_397 = _Cell(value_396)
                                                _stmt_stack[-1].append(value_397)
                                                value_398 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_397)
                                                if value_398:
                                                    with _roots.heap.statement_context:
                                                        value_399 = "file"
                                                        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_399,))
                                                        _stmt_stack[-1].append(value_400)
                                                        raise _Return(value_400)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_401 = "object"
                                                value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_401,))
                                                _stmt_stack[-1].append(value_402)
                                                raise _Return(value_402)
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
                                        value_166()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_403 = local_t2p_l1475_3ec11760ae_21
                                    value_404 = value_403 <= 8
                                    if value_404:
                                        def value_405():
                                            nonlocal local_t2p_l1475_3ec11760ae_21
                                            with _roots.heap.statement_context:
                                                value_406 = _Cell("Error")
                                                _stmt_stack[-1].append(value_406)
                                                value_407 = _Cell(True)
                                                _stmt_stack[-1].append(value_407)
                                                value_408 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_406, value_407)
                                                _stmt_stack[-1].append(value_408)
                                                value_409 = _Cell(value_408)
                                                _stmt_stack[-1].append(value_409)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_410 = "Unknown data type: "
                                                        value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_410,))
                                                        _stmt_stack[-1].append(value_411)
                                                        value_412 = _Cell(value_411)
                                                        _stmt_stack[-1].append(value_412)
                                                        value_413 = local_t2p_l1473_33b15d7068_7.get()
                                                        _stmt_stack[-1].append(value_413)
                                                        value_414 = _Cell(value_413)
                                                        _stmt_stack[-1].append(value_414)
                                                        value_415 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_414)
                                                        _stmt_stack[-1].append(value_415)
                                                        value_416 = _Cell(value_415)
                                                        _stmt_stack[-1].append(value_416)
                                                        value_417 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_416)
                                                        _stmt_stack[-1].append(value_417)
                                                        value_418 = _Cell(value_417)
                                                        _stmt_stack[-1].append(value_418)
                                                        value_419 = ""
                                                        value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_419,))
                                                        _stmt_stack[-1].append(value_420)
                                                        value_421 = _Cell(value_420)
                                                        _stmt_stack[-1].append(value_421)
                                                        value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_418, value_421)
                                                        _stmt_stack[-1].append(value_422)
                                                        value_423 = _Cell(value_422)
                                                        _stmt_stack[-1].append(value_423)
                                                        value_424 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_412, value_423)
                                                        _stmt_stack[-1].append(value_424)
                                                        value_425 = _Cell(value_424)
                                                        _stmt_stack[-1].append(value_425)
                                                        value_426 = _roots.keep(_Vector([value_425], 1))
                                                        local_t2p_l1489_0387b22330_426 = _roots.bind(_Cell(value_426))
                                                    value_428 = _roots.keep(local_t2p_l1489_0387b22330_426)
                                                    value_429 = value_428
                                                value_430 = _Cell(value_429)
                                                _stmt_stack[-1].append(value_430)
                                                value_431 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_409, value_430)
                                                _stmt_stack[-1].append(value_431)
                                                raise _Thrown("_exception_e18b50ad06c684", value_431, True)
                                        value_405()
                                    else:
                                        pass
                            except _Thrown as value_24:
                                if value_24.type_key == "_exception_b8e5c799aafd0c":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1490_39ba8a5477_431 = _roots.bind(_Cell(value_24.value))
                                else:
                                    raise
                        except BaseException as value_24:
                            value_23 = value_24
                        if not isinstance(value_23, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_23):
                                    pass
                            except BaseException as value_24:
                                value_23 = value_24
                        if value_23 is not None:
                            raise value_23
            _stmt_stack.append([])
            try:
                value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_433)
                raise _Return(value_433)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0bdeb7fc84 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0bdeb7fc84(state, local_t2p_l1771_dbf24c329b_0, local_t2p_l1772_72bdba7adb_1, local_t2p_l1773_d2f56b3abe_2, local_t2p_l1774_3bfeff7585_3, local_t2p_l1775_97ccce7152_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0bdeb7fc84"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bdeb7fc84, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bdeb7fc84:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bdeb7fc84 = True
    with state._heap.frame(state, (local_t2p_l1771_dbf24c329b_0, local_t2p_l1772_72bdba7adb_1, local_t2p_l1773_d2f56b3abe_2, local_t2p_l1774_3bfeff7585_3, local_t2p_l1775_97ccce7152_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("_a")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1776_f2ca7f733e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1776_f2ca7f733e_8)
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
                value_10 = local_t2p_l1776_f2ca7f733e_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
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
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l1775_97ccce7152_4.get()
                                    local_t2p_l1777_47f7a2cd25_15 = value_15
                                    _roots.scopes[-1].append(local_t2p_l1777_47f7a2cd25_15)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l1776_f2ca7f733e_8
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = local_t2p_l1777_47f7a2cd25_15
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_18, value_20)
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
                                value_22 = local_t2p_l1777_47f7a2cd25_15
                                value_23 = value_22
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("path")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1778_85a84d4ab1_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1778_85a84d4ab1_27)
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
                    value_29 = local_t2p_l1778_85a84d4ab1_27
                    value_30 = value_29.tag
                    value_31 = value_30 == 0
                    value_32 = value_31
                    if not value_31:
                        value_33 = local_t2p_l1778_85a84d4ab1_27
                        value_34 = value_33.tag
                        value_35 = value_34 == 1
                        value_32 = value_35
                    if value_32:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l1776_f2ca7f733e_8
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l1779_f7c40e9cf6_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l1779_f7c40e9cf6_39)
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
                                value_41 = "path"
                                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                local_t2p_l1780_ea4bdc3f08_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l1780_ea4bdc3f08_42)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_44 = _Vector([], 0)
                                            local_t2p_l1781_1b4cc8ff69_44 = _roots.bind(_Cell(value_44))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_46 = _roots.keep(local_t2p_l1781_1b4cc8ff69_44)
                                        value_47 = value_46
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l1782_c3dc9bbc4e_49 = value_49
                                    _roots.scopes[-1].append(local_t2p_l1782_c3dc9bbc4e_49)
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
                                    value_51 = local_t2p_l1779_f7c40e9cf6_39
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l1780_ea4bdc3f08_42
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l1782_c3dc9bbc4e_49
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(True)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_52, value_54, value_56, value_57)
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
                                value_59 = local_t2p_l1782_c3dc9bbc4e_49
                                value_60 = value_59
                            value_61 = _roots.keep(value_60)
                        value_36 = value_61
                    else:
                        value_62 = local_t2p_l1778_85a84d4ab1_27
                        value_36 = value_62
                    value_63 = _roots.keep(value_36)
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
                        value_64 = local_t2p_l1775_97ccce7152_4.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("path")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l1783_c846255eaf_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l1783_c846255eaf_67)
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
                        value_69 = local_t2p_l1783_c846255eaf_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "unshift"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l1784_efa9f9f464_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l1784_efa9f9f464_74)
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
                        value_76 = local_t2p_l1783_c846255eaf_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l1784_efa9f9f464_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l1785_f7aec42a27_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l1785_f7aec42a27_80)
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
                    value_82 = local_t2p_l1785_f7aec42a27_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l1783_c846255eaf_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l1784_efa9f9f464_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = local_t2p_l1771_dbf24c329b_0.get()
                            value_89 = _Cell(value_88)
                            value_90 = _Vector([value_89], 1)
                            local_t2p_l1786_18075c2c29_90 = _roots.bind(_Cell(value_90))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_92 = _roots.keep(local_t2p_l1786_18075c2c29_90)
                        value_93 = value_92
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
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
                value_97 = local_t2p_l1775_97ccce7152_4.get()
                _roots.operands[0].append(value_97)
                return value_97
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_98)
                return value_98
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7440fe89b4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7440fe89b4(state, local_t2p_l1855_109a78123b_0, local_t2p_l1856_7b4f91d086_1, local_t2p_l1857_e754516cbe_2, local_t2p_l1858_9f52d502c9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7440fe89b4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7440fe89b4, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7440fe89b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7440fe89b4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1855_109a78123b_0, local_t2p_l1856_7b4f91d086_1, local_t2p_l1857_e754516cbe_2, local_t2p_l1858_9f52d502c9_3, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92 = False
def fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92(state, local_t2p_l1959_956617fd9c_0, local_t2p_l1960_1baf76544d_1, local_t2p_l1961_2b72974e14_2, local_t2p_l1962_a090753d35_3, local_t2p_l1963_76f0b6ca26_4, local_t2p_l1964_7d83f17a53_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92 = True
    with state._heap.frame(state, (local_t2p_l1959_956617fd9c_0, local_t2p_l1960_1baf76544d_1, local_t2p_l1961_2b72974e14_2, local_t2p_l1962_a090753d35_3, local_t2p_l1963_76f0b6ca26_4, local_t2p_l1964_7d83f17a53_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1959_956617fd9c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1960_1baf76544d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1964_7d83f17a53_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1961_2b72974e14_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1962_a090753d35_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1963_76f0b6ca26_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_6f4a8393aa(state, value_8, value_10, value_12, value_14, value_16, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_47560a9dfb = False
def fn____npm_cache_packages_e149b34141797f1bdf_47560a9dfb(state, local_t2p_l2052_3fc2f58468_0, local_t2p_l2053_417bc2a860_1, local_t2p_l2054_6957ba8b43_2, local_t2p_l2055_903339b70d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_47560a9dfb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_47560a9dfb, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_47560a9dfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_47560a9dfb = True
    with state._heap.frame(state, (local_t2p_l2052_3fc2f58468_0, local_t2p_l2053_417bc2a860_1, local_t2p_l2054_6957ba8b43_2, local_t2p_l2055_903339b70d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2053_417bc2a860_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2055_903339b70d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2052_3fc2f58468_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2055_903339b70d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_0b85bc7c3a(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_68d42a17c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_68d42a17c3(state, local_t2p_l2060_27627d0809_0, local_t2p_l2061_8bd6a5e5f5_1, local_t2p_l2062_97c7cb64ef_2, local_t2p_l2063_eb7db15486_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_68d42a17c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_68d42a17c3, unit_961bc577af81, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_68d42a17c3:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_68d42a17c3 = True
    with state._heap.frame(state, (local_t2p_l2060_27627d0809_0, local_t2p_l2061_8bd6a5e5f5_1, local_t2p_l2062_97c7cb64ef_2, local_t2p_l2063_eb7db15486_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2061_8bd6a5e5f5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2063_eb7db15486_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2060_27627d0809_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2063_eb7db15486_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_c0b1108ce0(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c1a25b3073 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c1a25b3073(state, local_t2p_l2104_b1b175acc2_0, local_t2p_l2105_801448df85_1, local_t2p_l2106_051697abad_2, local_t2p_l2107_a0cbf44aea_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c1a25b3073"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1a25b3073, unit_4412a4f85fff, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1a25b3073:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1a25b3073 = True
    with state._heap.frame(state, (local_t2p_l2104_b1b175acc2_0, local_t2p_l2105_801448df85_1, local_t2p_l2106_051697abad_2, local_t2p_l2107_a0cbf44aea_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2105_801448df85_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2107_a0cbf44aea_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2104_b1b175acc2_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2107_a0cbf44aea_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_2fb56e507f(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2ab80fc06f = False
def fn____npm_cache_packages_e149b34141797f1bdf_2ab80fc06f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2ab80fc06f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ab80fc06f, unit_8bbb157562b1, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ab80fc06f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ab80fc06f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:7406")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("randomString")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function randomString(length = 10) {\n    const chars = \"abcdefghijklmnopqrstuvwxyz\";\n    let str = \"\";\n    for (let i = 0; i < length; i++) {\n        str += chars[Math.floor(Math.random() * chars.length)];\n    }\n    return str;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_ce09927f66(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_ce09927f66, invoke, clone, state._function_code(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_ce09927f66), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_747fd55af4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_747fd55af4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_747fd55af4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_747fd55af4, unit_8bbb157562b1, unit_b64f2ca93958
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_747fd55af4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_747fd55af4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11451")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("clone")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function clone(inst, def, params) {\n    const cl = new inst._zod.constr(def ?? inst._zod.def);\n    if (!def || params?.parent)\n        cl._zod.parent = inst;\n    return cl;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0727916406 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0727916406(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0727916406"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0727916406, unit_72f18560c671, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0727916406:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0727916406 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:15397")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("omit")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function omit(schema, mask) {\n    const currDef = schema._zod.def;\n    const checks = currDef.checks;\n    const hasChecks = checks && checks.length > 0;\n    if (hasChecks) {\n        throw new Error(\".omit() cannot be used on object schemas containing refinements\");\n    }\n    const omitted = new Set(maskedKeys(schema, mask));\n    const newShape = {};\n    mirrorShape(newShape, schema, Reflect.ownKeys(sourceShape(schema)).filter((key) => !omitted.has(key)));\n    return clone(schema, mergeDefs(currDef, { shape: newShape, checks: [] }));\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_e18c6906d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_e18c6906d6, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_e18c6906d6), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e = False
def fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e(state, local_t2p_l2156_3417de69d5_0, local_t2p_l2157_93a8b1c3f5_1, local_t2p_l2158_8e8c6bef3e_2, local_t2p_l2159_dafe2c5c42_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e, unit_b64f2ca93958, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e = True
    with state._heap.frame(state, (local_t2p_l2156_3417de69d5_0, local_t2p_l2157_93a8b1c3f5_1, local_t2p_l2158_8e8c6bef3e_2, local_t2p_l2159_dafe2c5c42_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2157_93a8b1c3f5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2159_dafe2c5c42_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2156_3417de69d5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2159_dafe2c5c42_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2159_dafe2c5c42_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_2291b0450a(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_60d82179a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_60d82179a6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_60d82179a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_60d82179a6, unit_178ba6e42234, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_60d82179a6:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_60d82179a6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:23663")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("codePointLength")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function codePointLength(str) {\n    const units = str.length;\n    if (!highSurrogate.test(str))\n        return units;\n    let count = units;\n    for (let i = 0; i < units - 1; i++) {\n        if ((str.charCodeAt(i) & 0xfc00) === 0xd800 && (str.charCodeAt(i + 1) & 0xfc00) === 0xdc00) {\n            count--;\n            i++;\n        }\n    }\n    return count;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_5a86a1f9ba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_5a86a1f9ba, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_5a86a1f9ba), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ab9f93fa9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ab9f93fa9(state, local_t2p_l2212_cbd54913f3_0, local_t2p_l2213_3f617efb4d_1, local_t2p_l2214_f5d40c78d1_2, local_t2p_l2215_cc92003ec6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ab9f93fa9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ab9f93fa9, unit_46f88973b4bb, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ab9f93fa9:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ab9f93fa9 = True
    with state._heap.frame(state, (local_t2p_l2212_cbd54913f3_0, local_t2p_l2213_3f617efb4d_1, local_t2p_l2214_f5d40c78d1_2, local_t2p_l2215_cc92003ec6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2213_3f617efb4d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2215_cc92003ec6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2212_cbd54913f3_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2215_cc92003ec6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa(state, local_t2p_l2224_9f4ab76236_0, local_t2p_l2225_53e40170c7_1, local_t2p_l2226_f180f521b0_2, local_t2p_l2227_2bd3d90331_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa, unit_71a4a3d5067f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa = True
    with state._heap.frame(state, (local_t2p_l2224_9f4ab76236_0, local_t2p_l2225_53e40170c7_1, local_t2p_l2226_f180f521b0_2, local_t2p_l2227_2bd3d90331_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2225_53e40170c7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2227_2bd3d90331_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2224_9f4ab76236_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2227_2bd3d90331_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_d47557f666(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f73970598 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f73970598(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f73970598"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f73970598, unit_8bbb157562b1, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f73970598:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f73970598 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:28494")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("hide")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function hide(inst, key, value) {\n    return own(inst, key, value, false);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_218e4a8f87(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_218e4a8f87, invoke, clone, state._function_code(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_218e4a8f87), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9cb2a80d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9cb2a80d9(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9cb2a80d9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9cb2a80d9, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_72f18560c671, unit_a4969f2b5aad, unit_a87369164ae0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9cb2a80d9:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9cb2a80d9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291(state)
                    def clone():
                        return value_3()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc(state)
                    def clone():
                        return value_6()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_c9c92ddc58(state)
                    def clone():
                        return value_12()
                    return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_c9c92ddc58, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_c9c92ddc58), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a(state)
                    def clone():
                        return value_15()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_08986260b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_08986260b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_08986260b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_08986260b9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_08986260b9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_08986260b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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
