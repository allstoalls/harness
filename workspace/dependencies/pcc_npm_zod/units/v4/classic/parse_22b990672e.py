# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_d91a9847a795, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic import errors_597d1f3f0f as unit_d91a9847a795
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ac586e5649.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1_135d58562b_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_5)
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
                        value_7 = local_t2p_l1_135d58562b_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "_parse"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l2_2f5406a576_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2_2f5406a576_12)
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
                        value_14 = local_t2p_l1_135d58562b_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l2_2f5406a576_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3_4724bf89c3_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_18)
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
                    value_20 = local_t2p_l3_4724bf89c3_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l1_135d58562b_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l2_2f5406a576_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_27, value_28, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _roots.keep(_Vector([value_31], 1))
                            local_t2p_l4_683efe3e44_32 = _roots.bind(_Cell(value_32))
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
                        value_34 = _roots.keep(local_t2p_l4_683efe3e44_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_39)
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
                value_41 = state.global____npm_cache_packages_e149b34141797f1bdf_1b77ab1101.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l5_b0cb50bf84_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_45)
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
                        value_47 = local_t2p_l5_b0cb50bf84_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = "_parseAsync"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l6_67104717c4_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l6_67104717c4_52)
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
                        value_54 = local_t2p_l5_b0cb50bf84_45
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l6_67104717c4_52
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_55, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l7_cf2c831fd4_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_58)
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
                    value_60 = local_t2p_l7_cf2c831fd4_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l5_b0cb50bf84_45
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l6_67104717c4_52
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_66 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_67, value_68, value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _roots.keep(_Vector([value_71], 1))
                            local_t2p_l8_73d7c64049_72 = _roots.bind(_Cell(value_72))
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
                        value_74 = _roots.keep(local_t2p_l8_73d7c64049_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_61, value_63, value_65, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_79)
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
                value_81 = state.global____npm_cache_packages_e149b34141797f1bdf_2dd7cb1bc2.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_83 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l9_48b1474cb7_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_85)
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
                        value_87 = local_t2p_l9_48b1474cb7_85
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = "_safeParse"
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l10_bfb1783f2d_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_92)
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
                        value_94 = local_t2p_l9_48b1474cb7_85
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l10_bfb1783f2d_92
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l11_3de17e38ad_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_98)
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
                    value_100 = local_t2p_l11_3de17e38ad_98
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l9_48b1474cb7_85
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l10_bfb1783f2d_92
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_106 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_107, value_108, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _roots.keep(_Vector([value_111], 1))
                            local_t2p_l12_ce5cecb714_112 = _roots.bind(_Cell(value_112))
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
                        value_114 = _roots.keep(local_t2p_l12_ce5cecb714_112)
                        value_115 = value_114
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = value_117
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_119)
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
                value_121 = state.global____npm_cache_packages_e149b34141797f1bdf_b3f76ff79b.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_123 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_124)
                        _stmt_stack[-1].append(value_125)
                        local_t2p_l13_7c5e0b83ce_125 = value_125
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_125)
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
                        value_127 = local_t2p_l13_7c5e0b83ce_125
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = "_safeParseAsync"
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_128, value_131)
                        _stmt_stack[-1].append(value_132)
                        local_t2p_l14_1e0578a88a_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_132)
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
                        value_134 = local_t2p_l13_7c5e0b83ce_125
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l14_1e0578a88a_132
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_135, value_137)
                        _stmt_stack[-1].append(value_138)
                        local_t2p_l15_c11a0aeb31_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_138)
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
                    value_140 = local_t2p_l15_c11a0aeb31_138
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = local_t2p_l13_7c5e0b83ce_125
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = local_t2p_l14_1e0578a88a_132
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_146 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_147, value_148, value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _roots.keep(_Vector([value_151], 1))
                            local_t2p_l16_0ee134e0ea_152 = _roots.bind(_Cell(value_152))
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
                        value_154 = _roots.keep(local_t2p_l16_0ee134e0ea_152)
                        value_155 = value_154
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_141, value_143, value_145, value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = value_157
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_122, value_159)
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
                value_161 = state.global____npm_cache_packages_e149b34141797f1bdf_d7f5920820.get()
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_163 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_164)
                        _stmt_stack[-1].append(value_165)
                        local_t2p_l17_abcbcd630c_165 = value_165
                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_165)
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
                        value_167 = local_t2p_l17_abcbcd630c_165
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = "_encode"
                        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_168, value_171)
                        _stmt_stack[-1].append(value_172)
                        local_t2p_l18_8601e4b9fd_172 = value_172
                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_172)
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
                        value_174 = local_t2p_l17_abcbcd630c_165
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = local_t2p_l18_8601e4b9fd_172
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_175, value_177)
                        _stmt_stack[-1].append(value_178)
                        local_t2p_l19_4c1a73dcb3_178 = value_178
                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_178)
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
                    value_180 = local_t2p_l19_4c1a73dcb3_178
                    value_181 = _Cell(value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = local_t2p_l17_abcbcd630c_165
                    value_183 = _Cell(value_182)
                    _stmt_stack[-1].append(value_183)
                    value_184 = local_t2p_l18_8601e4b9fd_172
                    value_185 = _Cell(value_184)
                    _stmt_stack[-1].append(value_185)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_186 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_189)
                            value_190 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_187, value_188, value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = _roots.keep(_Vector([value_191], 1))
                            local_t2p_l20_414de710bd_192 = _roots.bind(_Cell(value_192))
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
                        value_194 = _roots.keep(local_t2p_l20_414de710bd_192)
                        value_195 = value_194
                    value_196 = _Cell(value_195)
                    _stmt_stack[-1].append(value_196)
                    value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_181, value_183, value_185, value_196)
                    _stmt_stack[-1].append(value_197)
                    value_198 = value_197
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_162, value_199)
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
                value_201 = state.global____npm_cache_packages_e149b34141797f1bdf_04045c50d9.get()
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_203 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_204)
                        _stmt_stack[-1].append(value_205)
                        local_t2p_l21_5df930dc86_205 = value_205
                        _roots.scopes[-1].append(local_t2p_l21_5df930dc86_205)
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
                        value_207 = local_t2p_l21_5df930dc86_205
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = "_decode"
                        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_208, value_211)
                        _stmt_stack[-1].append(value_212)
                        local_t2p_l22_ac72df1520_212 = value_212
                        _roots.scopes[-1].append(local_t2p_l22_ac72df1520_212)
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
                        value_214 = local_t2p_l21_5df930dc86_205
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = local_t2p_l22_ac72df1520_212
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_215, value_217)
                        _stmt_stack[-1].append(value_218)
                        local_t2p_l23_70c7383ef8_218 = value_218
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_218)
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
                    value_220 = local_t2p_l23_70c7383ef8_218
                    value_221 = _Cell(value_220)
                    _stmt_stack[-1].append(value_221)
                    value_222 = local_t2p_l21_5df930dc86_205
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = local_t2p_l22_ac72df1520_212
                    value_225 = _Cell(value_224)
                    _stmt_stack[-1].append(value_225)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_226 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_229)
                            value_230 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_227, value_228, value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell(value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = _roots.keep(_Vector([value_231], 1))
                            local_t2p_l24_80c640f929_232 = _roots.bind(_Cell(value_232))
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
                        value_234 = _roots.keep(local_t2p_l24_80c640f929_232)
                        value_235 = value_234
                    value_236 = _Cell(value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_221, value_223, value_225, value_236)
                    _stmt_stack[-1].append(value_237)
                    value_238 = value_237
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_239)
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
                value_241 = state.global____npm_cache_packages_e149b34141797f1bdf_688a176f7f.get()
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_243 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_244)
                        _stmt_stack[-1].append(value_245)
                        local_t2p_l25_e68f9c066f_245 = value_245
                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_245)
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
                        value_247 = local_t2p_l25_e68f9c066f_245
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = "_encodeAsync"
                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_248, value_251)
                        _stmt_stack[-1].append(value_252)
                        local_t2p_l26_3953cfda15_252 = value_252
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_252)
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
                        value_254 = local_t2p_l25_e68f9c066f_245
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = local_t2p_l26_3953cfda15_252
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_255, value_257)
                        _stmt_stack[-1].append(value_258)
                        local_t2p_l27_bbe1d21ecf_258 = value_258
                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_258)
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
                    value_260 = local_t2p_l27_bbe1d21ecf_258
                    value_261 = _Cell(value_260)
                    _stmt_stack[-1].append(value_261)
                    value_262 = local_t2p_l25_e68f9c066f_245
                    value_263 = _Cell(value_262)
                    _stmt_stack[-1].append(value_263)
                    value_264 = local_t2p_l26_3953cfda15_252
                    value_265 = _Cell(value_264)
                    _stmt_stack[-1].append(value_265)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_266 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_268)
                            value_269 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_269)
                            value_270 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_267, value_268, value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = _roots.keep(_Vector([value_271], 1))
                            local_t2p_l28_fa5f01525c_272 = _roots.bind(_Cell(value_272))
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
                        value_274 = _roots.keep(local_t2p_l28_fa5f01525c_272)
                        value_275 = value_274
                    value_276 = _Cell(value_275)
                    _stmt_stack[-1].append(value_276)
                    value_277 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_261, value_263, value_265, value_276)
                    _stmt_stack[-1].append(value_277)
                    value_278 = value_277
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_242, value_279)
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
                value_281 = state.global____npm_cache_packages_e149b34141797f1bdf_d51884f989.get()
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_283 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_284)
                        _stmt_stack[-1].append(value_285)
                        local_t2p_l29_4c5d1997b2_285 = value_285
                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_285)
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
                        value_287 = local_t2p_l29_4c5d1997b2_285
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = "_decodeAsync"
                        value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_289,))
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_288, value_291)
                        _stmt_stack[-1].append(value_292)
                        local_t2p_l30_f4b3324412_292 = value_292
                        _roots.scopes[-1].append(local_t2p_l30_f4b3324412_292)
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
                        value_294 = local_t2p_l29_4c5d1997b2_285
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = local_t2p_l30_f4b3324412_292
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        value_298 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_295, value_297)
                        _stmt_stack[-1].append(value_298)
                        local_t2p_l31_c45a39a612_298 = value_298
                        _roots.scopes[-1].append(local_t2p_l31_c45a39a612_298)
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
                    value_300 = local_t2p_l31_c45a39a612_298
                    value_301 = _Cell(value_300)
                    _stmt_stack[-1].append(value_301)
                    value_302 = local_t2p_l29_4c5d1997b2_285
                    value_303 = _Cell(value_302)
                    _stmt_stack[-1].append(value_303)
                    value_304 = local_t2p_l30_f4b3324412_292
                    value_305 = _Cell(value_304)
                    _stmt_stack[-1].append(value_305)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_306 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_306)
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_308)
                            value_309 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_309)
                            value_310 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_307, value_308, value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = _roots.keep(_Vector([value_311], 1))
                            local_t2p_l32_adacdc6612_312 = _roots.bind(_Cell(value_312))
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
                        value_314 = _roots.keep(local_t2p_l32_adacdc6612_312)
                        value_315 = value_314
                    value_316 = _Cell(value_315)
                    _stmt_stack[-1].append(value_316)
                    value_317 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_301, value_303, value_305, value_316)
                    _stmt_stack[-1].append(value_317)
                    value_318 = value_317
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_282, value_319)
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
                value_321 = state.global____npm_cache_packages_e149b34141797f1bdf_2fb4dae707.get()
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_323 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_324)
                        _stmt_stack[-1].append(value_325)
                        local_t2p_l33_2273933e52_325 = value_325
                        _roots.scopes[-1].append(local_t2p_l33_2273933e52_325)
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
                        value_327 = local_t2p_l33_2273933e52_325
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = "_safeEncode"
                        value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_329,))
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_328, value_331)
                        _stmt_stack[-1].append(value_332)
                        local_t2p_l34_ff37ecc8ca_332 = value_332
                        _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_332)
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
                        value_334 = local_t2p_l33_2273933e52_325
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = local_t2p_l34_ff37ecc8ca_332
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_335, value_337)
                        _stmt_stack[-1].append(value_338)
                        local_t2p_l35_b2aa569bbd_338 = value_338
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_338)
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
                    value_340 = local_t2p_l35_b2aa569bbd_338
                    value_341 = _Cell(value_340)
                    _stmt_stack[-1].append(value_341)
                    value_342 = local_t2p_l33_2273933e52_325
                    value_343 = _Cell(value_342)
                    _stmt_stack[-1].append(value_343)
                    value_344 = local_t2p_l34_ff37ecc8ca_332
                    value_345 = _Cell(value_344)
                    _stmt_stack[-1].append(value_345)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_346 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(value_346)
                            _stmt_stack[-1].append(value_347)
                            value_348 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_348)
                            value_349 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_349)
                            value_350 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_347, value_348, value_349)
                            _stmt_stack[-1].append(value_350)
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            value_352 = _roots.keep(_Vector([value_351], 1))
                            local_t2p_l36_817f2a98e4_352 = _roots.bind(_Cell(value_352))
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
                        value_354 = _roots.keep(local_t2p_l36_817f2a98e4_352)
                        value_355 = value_354
                    value_356 = _Cell(value_355)
                    _stmt_stack[-1].append(value_356)
                    value_357 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_341, value_343, value_345, value_356)
                    _stmt_stack[-1].append(value_357)
                    value_358 = value_357
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_322, value_359)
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
                value_361 = state.global____npm_cache_packages_e149b34141797f1bdf_64db6a5ac4.get()
                _stmt_stack[-1].append(value_361)
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_363 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_363)
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_364)
                        _stmt_stack[-1].append(value_365)
                        local_t2p_l37_91a9f6584d_365 = value_365
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_365)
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
                        value_367 = local_t2p_l37_91a9f6584d_365
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = "_safeDecode"
                        value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_369,))
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_368, value_371)
                        _stmt_stack[-1].append(value_372)
                        local_t2p_l38_1ba6fabe56_372 = value_372
                        _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_372)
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
                        value_374 = local_t2p_l37_91a9f6584d_365
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = local_t2p_l38_1ba6fabe56_372
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_375, value_377)
                        _stmt_stack[-1].append(value_378)
                        local_t2p_l39_f5e4bdac94_378 = value_378
                        _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_378)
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
                    value_380 = local_t2p_l39_f5e4bdac94_378
                    value_381 = _Cell(value_380)
                    _stmt_stack[-1].append(value_381)
                    value_382 = local_t2p_l37_91a9f6584d_365
                    value_383 = _Cell(value_382)
                    _stmt_stack[-1].append(value_383)
                    value_384 = local_t2p_l38_1ba6fabe56_372
                    value_385 = _Cell(value_384)
                    _stmt_stack[-1].append(value_385)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_386 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_386)
                            value_387 = _Cell(value_386)
                            _stmt_stack[-1].append(value_387)
                            value_388 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_388)
                            value_389 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_389)
                            value_390 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_387, value_388, value_389)
                            _stmt_stack[-1].append(value_390)
                            value_391 = _Cell(value_390)
                            _stmt_stack[-1].append(value_391)
                            value_392 = _roots.keep(_Vector([value_391], 1))
                            local_t2p_l40_8779ef86a9_392 = _roots.bind(_Cell(value_392))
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
                        value_394 = _roots.keep(local_t2p_l40_8779ef86a9_392)
                        value_395 = value_394
                    value_396 = _Cell(value_395)
                    _stmt_stack[-1].append(value_396)
                    value_397 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_381, value_383, value_385, value_396)
                    _stmt_stack[-1].append(value_397)
                    value_398 = value_397
                value_399 = _Cell(value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_362, value_399)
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
                value_401 = state.global____npm_cache_packages_e149b34141797f1bdf_05d45a198d.get()
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell(value_401)
                _stmt_stack[-1].append(value_402)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_403 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_403)
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_404)
                        _stmt_stack[-1].append(value_405)
                        local_t2p_l41_2e65edf862_405 = value_405
                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_405)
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
                        value_407 = local_t2p_l41_2e65edf862_405
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = "_safeEncodeAsync"
                        value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_409,))
                        _stmt_stack[-1].append(value_410)
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_408, value_411)
                        _stmt_stack[-1].append(value_412)
                        local_t2p_l42_cf6373f4d7_412 = value_412
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_412)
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
                        value_414 = local_t2p_l41_2e65edf862_405
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = local_t2p_l42_cf6373f4d7_412
                        value_417 = _Cell(value_416)
                        _stmt_stack[-1].append(value_417)
                        value_418 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_415, value_417)
                        _stmt_stack[-1].append(value_418)
                        local_t2p_l43_afdf41e8b9_418 = value_418
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_418)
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
                    value_420 = local_t2p_l43_afdf41e8b9_418
                    value_421 = _Cell(value_420)
                    _stmt_stack[-1].append(value_421)
                    value_422 = local_t2p_l41_2e65edf862_405
                    value_423 = _Cell(value_422)
                    _stmt_stack[-1].append(value_423)
                    value_424 = local_t2p_l42_cf6373f4d7_412
                    value_425 = _Cell(value_424)
                    _stmt_stack[-1].append(value_425)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_426 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_426)
                            value_427 = _Cell(value_426)
                            _stmt_stack[-1].append(value_427)
                            value_428 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_428)
                            value_429 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_429)
                            value_430 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_427, value_428, value_429)
                            _stmt_stack[-1].append(value_430)
                            value_431 = _Cell(value_430)
                            _stmt_stack[-1].append(value_431)
                            value_432 = _roots.keep(_Vector([value_431], 1))
                            local_t2p_l44_98e87f3811_432 = _roots.bind(_Cell(value_432))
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
                        value_434 = _roots.keep(local_t2p_l44_98e87f3811_432)
                        value_435 = value_434
                    value_436 = _Cell(value_435)
                    _stmt_stack[-1].append(value_436)
                    value_437 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_421, value_423, value_425, value_436)
                    _stmt_stack[-1].append(value_437)
                    value_438 = value_437
                value_439 = _Cell(value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_402, value_439)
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
                value_441 = state.global____npm_cache_packages_e149b34141797f1bdf_8b04d1e5d8.get()
                _stmt_stack[-1].append(value_441)
                value_442 = _Cell(value_441)
                _stmt_stack[-1].append(value_442)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_443 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_443)
                        value_444 = _Cell(value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_444)
                        _stmt_stack[-1].append(value_445)
                        local_t2p_l45_43479e4ff3_445 = value_445
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_445)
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
                        value_447 = local_t2p_l45_43479e4ff3_445
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = "_safeDecodeAsync"
                        value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_448, value_451)
                        _stmt_stack[-1].append(value_452)
                        local_t2p_l46_1d7e83e9bb_452 = value_452
                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_452)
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
                        value_454 = local_t2p_l45_43479e4ff3_445
                        value_455 = _Cell(value_454)
                        _stmt_stack[-1].append(value_455)
                        value_456 = local_t2p_l46_1d7e83e9bb_452
                        value_457 = _Cell(value_456)
                        _stmt_stack[-1].append(value_457)
                        value_458 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_455, value_457)
                        _stmt_stack[-1].append(value_458)
                        local_t2p_l47_e24738c294_458 = value_458
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_458)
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
                    value_460 = local_t2p_l47_e24738c294_458
                    value_461 = _Cell(value_460)
                    _stmt_stack[-1].append(value_461)
                    value_462 = local_t2p_l45_43479e4ff3_445
                    value_463 = _Cell(value_462)
                    _stmt_stack[-1].append(value_463)
                    value_464 = local_t2p_l46_1d7e83e9bb_452
                    value_465 = _Cell(value_464)
                    _stmt_stack[-1].append(value_465)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_466 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                            _stmt_stack[-1].append(value_466)
                            value_467 = _Cell(value_466)
                            _stmt_stack[-1].append(value_467)
                            value_468 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_468)
                            value_469 = _Cell("ZodRealError")
                            _stmt_stack[-1].append(value_469)
                            value_470 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_467, value_468, value_469)
                            _stmt_stack[-1].append(value_470)
                            value_471 = _Cell(value_470)
                            _stmt_stack[-1].append(value_471)
                            value_472 = _roots.keep(_Vector([value_471], 1))
                            local_t2p_l48_6e13c3f6c3_472 = _roots.bind(_Cell(value_472))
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
                        value_474 = _roots.keep(local_t2p_l48_6e13c3f6c3_472)
                        value_475 = value_474
                    value_476 = _Cell(value_475)
                    _stmt_stack[-1].append(value_476)
                    value_477 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_461, value_463, value_465, value_476)
                    _stmt_stack[-1].append(value_477)
                    value_478 = value_477
                value_479 = _Cell(value_478)
                _stmt_stack[-1].append(value_479)
                value_480 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_442, value_479)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f, unit_6b5c5ea96b87, unit_d91a9847a795
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_npm_zod.units.v4.classic import errors_597d1f3f0f as unit_d91a9847a795
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                value_4 = _Cell(value_3)
                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                value_6 = _Cell(value_5)
                value_7 = _Vector([value_2, value_4, value_6], 3)
                local_t2p_l49_dfa465f779_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l49_dfa465f779_7
                _roots.operands[0].append(value_9)
                return value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071 = False
def fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a = False
def fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("parse")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("parse_99")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_680f33f644(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_680f33f644, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_680f33f644), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("parseAsync")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("parseAsync_163")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325(state)
                    def clone():
                        return value_14()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("safeParse")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("safeParse_237")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_29463677f6(state)
                    def clone():
                        return value_23()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_29463677f6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_29463677f6), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("safeParseAsync")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("safeParseAsync_309")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_275288a96a(state)
                    def clone():
                        return value_32()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_275288a96a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_275288a96a), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("validate")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("validate")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_39)
                def value_40():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853(state)
                    def clone():
                        return value_40()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853), (state, ))
                value_41 = _roots.keep(value_40())
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_37, value_38, value_39, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("validateAsync")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("validateAsync")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_47)
                def value_48():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853(state)
                    def clone():
                        return value_48()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853), (state, ))
                value_49 = _roots.keep(value_48())
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_45, value_46, value_47, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("encode")
                _stmt_stack[-1].append(value_53)
                value_54 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("encode_470")
                _stmt_stack[-1].append(value_56)
                def value_57():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce(state)
                    def clone():
                        return value_57()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce), (state, ))
                value_58 = _roots.keep(value_57())
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_53, value_55, value_56, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("decode")
                _stmt_stack[-1].append(value_62)
                value_63 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("decode_536")
                _stmt_stack[-1].append(value_65)
                def value_66():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9(state)
                    def clone():
                        return value_66()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9), (state, ))
                value_67 = _roots.keep(value_66())
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_62, value_64, value_65, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("encodeAsync")
                _stmt_stack[-1].append(value_71)
                value_72 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("encodeAsync_602")
                _stmt_stack[-1].append(value_74)
                def value_75():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768(state)
                    def clone():
                        return value_75()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768), (state, ))
                value_76 = _roots.keep(value_75())
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_71, value_73, value_74, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("decodeAsync")
                _stmt_stack[-1].append(value_80)
                value_81 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("decodeAsync_678")
                _stmt_stack[-1].append(value_83)
                def value_84():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800(state)
                    def clone():
                        return value_84()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800), (state, ))
                value_85 = _roots.keep(value_84())
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_80, value_82, value_83, value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("safeEncode")
                _stmt_stack[-1].append(value_89)
                value_90 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("safeEncode_754")
                _stmt_stack[-1].append(value_92)
                def value_93():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_78c9915003(state)
                    def clone():
                        return value_93()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_78c9915003, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_78c9915003), (state, ))
                value_94 = _roots.keep(value_93())
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_89, value_91, value_92, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("safeDecode")
                _stmt_stack[-1].append(value_98)
                value_99 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("safeDecode_828")
                _stmt_stack[-1].append(value_101)
                def value_102():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6(state)
                    def clone():
                        return value_102()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6), (state, ))
                value_103 = _roots.keep(value_102())
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_98, value_100, value_101, value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("safeEncodeAsync")
                _stmt_stack[-1].append(value_107)
                value_108 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell("safeEncodeAsync_902")
                _stmt_stack[-1].append(value_110)
                def value_111():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf(state)
                    def clone():
                        return value_111()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf), (state, ))
                value_112 = _roots.keep(value_111())
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_107, value_109, value_110, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("safeDecodeAsync")
                _stmt_stack[-1].append(value_116)
                value_117 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("safeDecodeAsync_986")
                _stmt_stack[-1].append(value_119)
                def value_120():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e(state)
                    def clone():
                        return value_120()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e), (state, ))
                value_121 = _roots.keep(value_120())
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_116, value_118, value_119, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_44, value_52, value_61, value_70, value_79, value_88, value_97, value_106, value_115, value_124], 14))
                local_t2p_l50_a93244f920_125 = _roots.bind(_Cell(value_125))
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
                value_127 = local_t2p_l50_a93244f920_125
                _roots.operands[0].append(value_127)
                return value_127
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodRealError")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("./errors.js")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _roots.keep(_Vector([value_7], 1))
                local_t2p_l51_495981ac44_8 = _roots.bind(_Cell(value_8))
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
                value_10 = local_t2p_l51_495981ac44_8
                _roots.operands[0].append(value_10)
                return value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853 = False
def fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657, unit_d91a9847a795
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657:
        from pcc_npm_zod.units.v4.classic import errors_597d1f3f0f as unit_d91a9847a795
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_05a38b9c1a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_05a38b9c1a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_680f33f644(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_680f33f644"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ac586e5649.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1b77ab1101.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_29463677f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29463677f6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2dd7cb1bc2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_275288a96a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_275288a96a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b3f76ff79b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d7f5920820.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_04045c50d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_688a176f7f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d51884f989.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_78c9915003(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78c9915003"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2fb4dae707.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64db6a5ac4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_05d45a198d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8b04d1e5d8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed = False
def fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("parse")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed = False
def fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("parseAsync")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8283c91258 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8283c91258(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8283c91258"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8283c91258, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8283c91258:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8283c91258 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("safeParse")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec097da052 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec097da052(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec097da052"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec097da052, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec097da052:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec097da052 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("safeParseAsync")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("encode")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("decode")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("encodeAsync")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_727b884543 = False
def fn____npm_cache_packages_e149b34141797f1bdf_727b884543(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_727b884543"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_727b884543, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_727b884543:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_727b884543 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("decodeAsync")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("safeEncode")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("safeDecode")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("safeEncodeAsync")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("safeDecodeAsync")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_b58aec3993(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b58aec3993"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3(state)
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
