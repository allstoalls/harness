# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5c830a3d0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5c830a3d0(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, local_t2p_l88_53a4f681e3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5c830a3d0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5c830a3d0, unit_00eb3e0eb282, unit_0fd696333616, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5c830a3d0:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5c830a3d0 = True
    with state._heap.frame(state, (local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, local_t2p_l88_53a4f681e3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l89_8ab40717a2_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l89_8ab40717a2_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_url"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l90_7eadb0def4_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l89_8ab40717a2_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l90_7eadb0def4_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l91_73f9084c56_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l91_73f9084c56_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l91_73f9084c56_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l89_8ab40717a2_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l90_7eadb0def4_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_5f44715d90.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodURL")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l92_887e886a3b_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l92_887e886a3b_33)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_35 = local_t2p_l92_887e886a3b_33
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell("protocol")
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("httpProtocol")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_36, value_37, value_44)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_46 = local_t2p_l92_887e886a3b_33
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("hostname")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell("domain")
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_47, value_48, value_55)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_57 = local_t2p_l92_887e886a3b_33
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_59 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell("util")
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _Cell("util")
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_60, value_61, value_62)
                                            _stmt_stack[-1].append(value_63)
                                            local_t2p_l93_bae8f70828_63 = value_63
                                            _roots.scopes[-1].append(local_t2p_l93_bae8f70828_63)
                                        with _roots.heap.statement_context:
                                            value_65 = local_t2p_l93_bae8f70828_63
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = "normalizeParams"
                                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                                            _stmt_stack[-1].append(value_70)
                                            local_t2p_l94_457d2acd90_70 = value_70
                                            _roots.scopes[-1].append(local_t2p_l94_457d2acd90_70)
                                        with _roots.heap.statement_context:
                                            value_72 = local_t2p_l93_bae8f70828_63
                                            value_73 = _Cell(value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = local_t2p_l94_457d2acd90_70
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                                            _stmt_stack[-1].append(value_76)
                                            local_t2p_l95_83189293b8_76 = value_76
                                            _roots.scopes[-1].append(local_t2p_l95_83189293b8_76)
                                        value_78 = local_t2p_l95_83189293b8_76
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = local_t2p_l93_bae8f70828_63
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = local_t2p_l94_457d2acd90_70
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        def value_84():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_85 = local_t2p_l88_53a4f681e3_3.get()
                                                    value_86 = _Cell(value_85)
                                                    value_87 = _Vector([value_86], 1)
                                                    local_t2p_l96_15cb31a92e_87 = _roots.bind(_Cell(value_87))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_89 = _roots.keep(local_t2p_l96_15cb31a92e_87)
                                                value_90 = value_89
                                            return value_90
                                        value_91 = _roots.keep(value_84())
                                        value_92 = _Cell(value_91)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = value_93
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_58, value_95)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_97 = local_t2p_l92_887e886a3b_33
                                value_98 = value_97
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _roots.keep(_Vector([value_32, value_99], 2))
                            local_t2p_l97_710aa6b62f_100 = _roots.bind(_Cell(value_100))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_102 = _roots.keep(local_t2p_l97_710aa6b62f_100)
                        value_103 = value_102
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = value_105
                _roots.operands[0].append(value_106)
                return value_106
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_107)
                return value_107
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_56447547ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_56447547ee(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_56447547ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_56447547ee, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_56447547ee:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_56447547ee = True
    with state._heap.frame(state, (local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l118_0f6ac37989_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l118_0f6ac37989_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_cuid"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l119_ee62bc8e3f_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l118_0f6ac37989_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l119_ee62bc8e3f_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l120_83e9545801_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l120_83e9545801_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l120_83e9545801_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l118_0f6ac37989_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l119_ee62bc8e3f_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_8611dfa70c.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodCUID")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l117_eddef7ff3e_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l121_e79894b9e9_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l121_e79894b9e9_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e719221fc6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e719221fc6(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e719221fc6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e719221fc6, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e719221fc6:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e719221fc6 = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l126_a538c967b7_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l126_a538c967b7_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l126_a538c967b7_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_cuid2"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l127_ca7e0756c7_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l126_a538c967b7_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l127_ca7e0756c7_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l128_3a025aedb1_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l128_3a025aedb1_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l126_a538c967b7_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l127_ca7e0756c7_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_bd7ac80578.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodCUID2")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l125_dfc203f750_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l129_56603719a4_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l129_56603719a4_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_afbfc70c43 = False
def fn____npm_cache_packages_e149b34141797f1bdf_afbfc70c43(state, local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_afbfc70c43"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_afbfc70c43, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_afbfc70c43:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_afbfc70c43 = True
    with state._heap.frame(state, (local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l370_2b87c65c33_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l370_2b87c65c33_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l370_2b87c65c33_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_uint64"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l371_6ecd3c440e_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l371_6ecd3c440e_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l370_2b87c65c33_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l371_6ecd3c440e_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l372_e9c71ca793_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l372_e9c71ca793_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l372_e9c71ca793_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l370_2b87c65c33_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l371_6ecd3c440e_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_dfe335f00b.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodBigIntFormat")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l369_94f30f14f9_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l373_fd1ef3ff75_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l373_fd1ef3ff75_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2229deb43a = False
def fn____npm_cache_packages_e149b34141797f1bdf_2229deb43a(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2229deb43a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2229deb43a, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2229deb43a:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2229deb43a = True
    with state._heap.frame(state, (local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l378_4cbf8bf8ea_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l378_4cbf8bf8ea_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l378_4cbf8bf8ea_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_symbol"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l379_bc5cb47596_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l379_bc5cb47596_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l378_4cbf8bf8ea_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l379_bc5cb47596_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l380_2a14d53fa9_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l380_2a14d53fa9_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l380_2a14d53fa9_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l378_4cbf8bf8ea_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l379_bc5cb47596_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_149a01bcb0.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodSymbol")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l377_3c3776ac74_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l381_1f63369ed3_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l381_1f63369ed3_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f69bc848e9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f69bc848e9(state, local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2, local_t2p_l1272_9f2f24446b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f69bc848e9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f69bc848e9, unit_0afbff367454, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f69bc848e9:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f69bc848e9 = True
    with state._heap.frame(state, (local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2, local_t2p_l1272_9f2f24446b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1272_9f2f24446b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1269_3d3f5a42c0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1270_8ea8a6f395_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1272_9f2f24446b_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1272_9f2f24446b_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_be3b023f9b(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4e0d4f4e02 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4e0d4f4e02(state, local_t2p_l1540_6320537a83_0, local_t2p_l1541_ba1e5be0e1_1, local_t2p_l1542_f50184dca6_2, local_t2p_l1543_5841177602_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4e0d4f4e02"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e0d4f4e02, unit_a0a484c5344e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e0d4f4e02:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e0d4f4e02 = True
    with state._heap.frame(state, (local_t2p_l1540_6320537a83_0, local_t2p_l1541_ba1e5be0e1_1, local_t2p_l1542_f50184dca6_2, local_t2p_l1543_5841177602_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1541_ba1e5be0e1_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1543_5841177602_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1540_6320537a83_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1543_5841177602_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1543_5841177602_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_398caa0b18(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e04e12c15b = False
def fn____npm_cache_packages_e149b34141797f1bdf_e04e12c15b(state, local_t2p_l1654_2f434f69d8_0, local_t2p_l1655_2e621b3027_1, local_t2p_l1656_22616d5f26_2, local_t2p_l1657_176301b59b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e04e12c15b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e04e12c15b, unit_e53d153a4575
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e04e12c15b:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_b as unit_e53d153a4575
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e04e12c15b = True
    with state._heap.frame(state, (local_t2p_l1654_2f434f69d8_0, local_t2p_l1655_2e621b3027_1, local_t2p_l1656_22616d5f26_2, local_t2p_l1657_176301b59b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1657_176301b59b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1654_2f434f69d8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1655_2e621b3027_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1656_22616d5f26_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_5b8e6e02e6(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d5349d2fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d5349d2fe(state, local_t2p_l1748_bf64237973_0, local_t2p_l1749_56fde570e9_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d5349d2fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d5349d2fe, unit_1b50368bf055, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d5349d2fe:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_0 as unit_1b50368bf055
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d5349d2fe = True
    with state._heap.frame(state, (local_t2p_l1748_bf64237973_0, local_t2p_l1749_56fde570e9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1749_56fde570e9_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1749_56fde570e9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:4630:4636:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l1749_56fde570e9_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1748_bf64237973_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_71b8da88ca(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_71b8da88ca, invoke, clone, state._function_code(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_71b8da88ca), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e587f88739 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e587f88739(state, local_t2p_l1821_0790a6e4dc_0, local_t2p_l1822_f71eb15f2a_1, local_t2p_l1823_5641d3b67c_2, local_t2p_l1824_952d32cf88_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e587f88739"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e587f88739, unit_8919bab78af2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e587f88739:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e587f88739 = True
    with state._heap.frame(state, (local_t2p_l1821_0790a6e4dc_0, local_t2p_l1822_f71eb15f2a_1, local_t2p_l1823_5641d3b67c_2, local_t2p_l1824_952d32cf88_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1824_952d32cf88_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1821_0790a6e4dc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1822_f71eb15f2a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1823_5641d3b67c_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1824_952d32cf88_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1824_952d32cf88_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_2d6542c5a4(state, value_6, value_8, value_10, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_11e2cc14f9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_11e2cc14f9(state, local_t2p_l1867_e9ac9d80de_0, local_t2p_l1868_f25c87dba6_1, local_t2p_l1869_cfd063d77a_2, local_t2p_l1870_dd6130e573_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_11e2cc14f9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_11e2cc14f9, unit_a0a484c5344e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_11e2cc14f9:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_11e2cc14f9 = True
    with state._heap.frame(state, (local_t2p_l1867_e9ac9d80de_0, local_t2p_l1868_f25c87dba6_1, local_t2p_l1869_cfd063d77a_2, local_t2p_l1870_dd6130e573_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1870_dd6130e573_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1867_e9ac9d80de_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1868_f25c87dba6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1869_cfd063d77a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1870_dd6130e573_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1870_dd6130e573_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_3e011cac3f(state, value_6, value_8, value_10, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7f1e9b9b79 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7f1e9b9b79(state, local_t2p_l1892_7e834fefd5_0, local_t2p_l1893_8b144a1ce0_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f1e9b9b79"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f1e9b9b79, unit_1b50368bf055, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f1e9b9b79:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_0 as unit_1b50368bf055
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f1e9b9b79 = True
    with state._heap.frame(state, (local_t2p_l1892_7e834fefd5_0, local_t2p_l1893_8b144a1ce0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1893_8b144a1ce0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1893_8b144a1ce0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:5603:5607:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l1893_8b144a1ce0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1892_7e834fefd5_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_219dfd74f6(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_219dfd74f6, invoke, clone, state._function_code(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_219dfd74f6), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf56b42cc8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf56b42cc8(state, local_t2p_l1967_f4d726422e_0, local_t2p_l1968_aa7fe8e065_1):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf56b42cc8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf56b42cc8, unit_0afbff367454, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf56b42cc8:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf56b42cc8 = True
    with state._heap.frame(state, (local_t2p_l1967_f4d726422e_0, local_t2p_l1968_aa7fe8e065_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1967_f4d726422e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1968_aa7fe8e065_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1969_f58017f353_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1969_f58017f353_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l1969_f58017f353_7
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell("@t2:async:6074:6078:parameterInput")
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l1968_aa7fe8e065_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(0.0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_12, value_13, value_18)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_20 = local_t2p_l1969_f58017f353_7
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("@t2:async:6080:6086:parameterInput")
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l1968_aa7fe8e065_1.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(1.0)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_21, value_22, value_27)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_29 = local_t2p_l1969_f58017f353_7
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("data_6074")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("data")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_30, value_31, value_32, value_33)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_35 = local_t2p_l1969_f58017f353_7
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("params_6080")
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("params")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(True)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_36, value_37, value_38, value_39)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_41 = local_t2p_l1969_f58017f353_7
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            def value_43():
                                def invoke(argument0):
                                    return unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_31d9bcbb7f(state, _Cell(argument0))
                                def clone():
                                    return value_43()
                                return _Function(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_31d9bcbb7f, invoke, clone, state._function_code(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_31d9bcbb7f), (state, ))
                            value_44 = _roots.keep(value_43())
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_42, value_45)
                            _stmt_stack[-1].append(value_46)
                            raise _Return(value_46)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1970_b71adb3bff_46 = _roots.bind(_Cell(value_10.value))
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l1969_f58017f353_7
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l1970_b71adb3bff_46.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_49, value_51)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_53 = local_t2p_l1969_f58017f353_7
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    raise _Return(value_55)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            pass
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9124db70 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc9124db70(state, local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1, local_t2p_l1997_acde40acd6_2, local_t2p_l1998_b44d98d499_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc9124db70"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9124db70, unit_a0a484c5344e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9124db70:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9124db70 = True
    with state._heap.frame(state, (local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1, local_t2p_l1997_acde40acd6_2, local_t2p_l1998_b44d98d499_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1998_b44d98d499_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1995_68253e7ea1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1996_356c446084_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1997_acde40acd6_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1998_b44d98d499_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5273443a44(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ed1810a58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ed1810a58(state, local_t2p_l2056_5152425bb9_0, local_t2p_l2057_144e9cf091_1, local_t2p_l2058_19d22b17ee_2, local_t2p_l2059_8a28fed5bd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ed1810a58"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ed1810a58, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ed1810a58:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ed1810a58 = True
    with state._heap.frame(state, (local_t2p_l2056_5152425bb9_0, local_t2p_l2057_144e9cf091_1, local_t2p_l2058_19d22b17ee_2, local_t2p_l2059_8a28fed5bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                                _stmt_stack[-1].append(value_7)
                                local_t2p_l2060_27627d0809_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l2060_27627d0809_7)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_9 = local_t2p_l2060_27627d0809_7
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = "aggregateChecks"
                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l2061_8bd6a5e5f5_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l2061_8bd6a5e5f5_14)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_16 = local_t2p_l2060_27627d0809_7
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l2061_8bd6a5e5f5_14
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l2062_97c7cb64ef_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l2062_97c7cb64ef_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = local_t2p_l2062_97c7cb64ef_20
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l2060_27627d0809_7
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l2061_8bd6a5e5f5_14
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = local_t2p_l2059_8a28fed5bd_3.get()
                                    value_29 = _Cell(value_28)
                                    value_30 = _Vector([value_29], 1)
                                    local_t2p_l2063_eb7db15486_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l2063_eb7db15486_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("format")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l2064_4787004fb5_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l2064_4787004fb5_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l2064_4787004fb5_39
                    value_42 = value_41.tag
                    value_43 = value_42 == 0
                    value_44 = value_43
                    if not value_43:
                        value_45 = local_t2p_l2064_4787004fb5_39
                        value_46 = value_45.tag
                        value_47 = value_46 == 1
                        value_44 = value_47
                    if value_44:
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_49)
                        value_48 = value_49
                    else:
                        value_50 = local_t2p_l2064_4787004fb5_39
                        value_48 = value_50
                    value_51 = _roots.keep(value_48)
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0144cc5ef0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0144cc5ef0(state, local_t2p_l2065_f818bd569b_0, local_t2p_l2066_d5a66c5a64_1, local_t2p_l2067_d8eca857ac_2, local_t2p_l2068_5377bab668_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0144cc5ef0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0144cc5ef0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0144cc5ef0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0144cc5ef0 = True
    with state._heap.frame(state, (local_t2p_l2065_f818bd569b_0, local_t2p_l2066_d5a66c5a64_1, local_t2p_l2067_d8eca857ac_2, local_t2p_l2068_5377bab668_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2068_5377bab668_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2065_f818bd569b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2066_d5a66c5a64_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2068_5377bab668_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_3ed1810a58(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_415b59358e = False
def fn____npm_cache_packages_e149b34141797f1bdf_415b59358e(state, local_t2p_l2095_3d3e3e9249_0, local_t2p_l2096_4af9f99203_1, local_t2p_l2097_bcef4ff140_2, local_t2p_l2098_c450038df6_3, local_t2p_l2099_6c4d28240f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_415b59358e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_415b59358e, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9afd73769868, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_415b59358e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_415b59358e = True
    with state._heap.frame(state, (local_t2p_l2095_3d3e3e9249_0, local_t2p_l2096_4af9f99203_1, local_t2p_l2097_bcef4ff140_2, local_t2p_l2098_c450038df6_3, local_t2p_l2099_6c4d28240f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2098_c450038df6_3.get()
                        local_t2p_l2100_975617c521_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2100_975617c521_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2100_975617c521_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2101_1e0f983156_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2101_1e0f983156_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l2100_975617c521_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2101_1e0f983156_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2102_2598e014ed_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2102_2598e014ed_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2102_2598e014ed_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2100_975617c521_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2101_1e0f983156_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2103_5cfb7cc800_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2103_5cfb7cc800_29)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_31 = local_t2p_l2103_5cfb7cc800_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "regex"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l2104_b1b175acc2_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l2104_b1b175acc2_36)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_38 = local_t2p_l2103_5cfb7cc800_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2104_b1b175acc2_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l2105_801448df85_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l2105_801448df85_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l2105_801448df85_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l2103_5cfb7cc800_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l2104_b1b175acc2_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = _Vector([], 0)
                                        local_t2p_l2106_051697abad_50 = _roots.bind(_Cell(value_50))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = _roots.keep(local_t2p_l2106_051697abad_50)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l2099_6c4d28240f_4.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_53, value_55)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l2106_051697abad_50)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l2107_a0cbf44aea_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l2107_a0cbf44aea_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6bde4f4aad = False
def fn____npm_cache_packages_e149b34141797f1bdf_6bde4f4aad(state, local_t2p_l2159_dafe2c5c42_0, local_t2p_l2160_492c193f66_1, local_t2p_l2161_f4c16a19cc_2, local_t2p_l2162_9f7c4d84a0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6bde4f4aad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bde4f4aad, unit_8370d0d48394, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bde4f4aad:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_5 as unit_8370d0d48394
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bde4f4aad = True
    with state._heap.frame(state, (local_t2p_l2159_dafe2c5c42_0, local_t2p_l2160_492c193f66_1, local_t2p_l2161_f4c16a19cc_2, local_t2p_l2162_9f7c4d84a0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2162_9f7c4d84a0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2159_dafe2c5c42_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2160_492c193f66_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2161_f4c16a19cc_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2162_9f7c4d84a0_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8370d0d48394.fn____npm_cache_packages_e149b34141797f1bdf_8816760bc6(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e0f3b32a13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e0f3b32a13(state, local_t2p_l2163_6d3055cabd_0, local_t2p_l2164_d42d538b08_1, local_t2p_l2165_2db45e4e8b_2, local_t2p_l2166_d0676de4a1_3, local_t2p_l2167_87c3888e67_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e0f3b32a13"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0f3b32a13, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9afd73769868, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0f3b32a13:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0f3b32a13 = True
    with state._heap.frame(state, (local_t2p_l2163_6d3055cabd_0, local_t2p_l2164_d42d538b08_1, local_t2p_l2165_2db45e4e8b_2, local_t2p_l2166_d0676de4a1_3, local_t2p_l2167_87c3888e67_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2166_d0676de4a1_3.get()
                        local_t2p_l2168_ed4a0afd03_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2168_ed4a0afd03_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2168_ed4a0afd03_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2169_c902aa9eac_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2169_c902aa9eac_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l2168_ed4a0afd03_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2169_c902aa9eac_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2170_7df8a7419c_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2170_7df8a7419c_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2170_7df8a7419c_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2168_ed4a0afd03_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2169_c902aa9eac_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2171_ce8cce2c40_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2171_ce8cce2c40_29)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_31 = local_t2p_l2171_ce8cce2c40_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "minLength"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l2172_eb77ed1e84_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l2172_eb77ed1e84_36)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_38 = local_t2p_l2171_ce8cce2c40_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2172_eb77ed1e84_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l2173_c718be7f16_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l2173_c718be7f16_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l2173_c718be7f16_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l2171_ce8cce2c40_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l2172_eb77ed1e84_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = _Vector([], 0)
                                        local_t2p_l2174_e12d54565e_50 = _roots.bind(_Cell(value_50))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = _roots.keep(local_t2p_l2174_e12d54565e_50)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l2167_87c3888e67_4.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_53, value_55)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l2174_e12d54565e_50)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l2175_b072bcca05_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l2175_b072bcca05_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e78f41c85 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e78f41c85(state, local_t2p_l2227_2bd3d90331_0, local_t2p_l2228_f8682416b5_1, local_t2p_l2229_0b4e5c2943_2, local_t2p_l2230_93866a0b9b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e78f41c85"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e78f41c85, unit_0afbff367454, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e78f41c85:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e78f41c85 = True
    with state._heap.frame(state, (local_t2p_l2227_2bd3d90331_0, local_t2p_l2228_f8682416b5_1, local_t2p_l2229_0b4e5c2943_2, local_t2p_l2230_93866a0b9b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2230_93866a0b9b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2227_2bd3d90331_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2228_f8682416b5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2229_0b4e5c2943_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2230_93866a0b9b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_8529e6f4aa(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bdc22c1cf1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bdc22c1cf1(state, local_t2p_l2277_ea4ee45495_0, local_t2p_l2278_1ac2de322d_1, local_t2p_l2279_cf686790b4_2, local_t2p_l2280_3e4f9a1b51_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bdc22c1cf1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdc22c1cf1, unit_c2860a9a99e2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdc22c1cf1:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_1 as unit_c2860a9a99e2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdc22c1cf1 = True
    with state._heap.frame(state, (local_t2p_l2277_ea4ee45495_0, local_t2p_l2278_1ac2de322d_1, local_t2p_l2279_cf686790b4_2, local_t2p_l2280_3e4f9a1b51_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2280_3e4f9a1b51_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2277_ea4ee45495_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2278_1ac2de322d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2279_cf686790b4_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_2c46dfa12f(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_54f8d9e0e8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_54f8d9e0e8(state, local_t2p_l2410_073e2042a6_0, local_t2p_l2411_6b69dab564_1, local_t2p_l2412_688feffcb4_2, local_t2p_l2413_9752f6d49a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_54f8d9e0e8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f8d9e0e8, unit_8919bab78af2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f8d9e0e8:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f8d9e0e8 = True
    with state._heap.frame(state, (local_t2p_l2410_073e2042a6_0, local_t2p_l2411_6b69dab564_1, local_t2p_l2412_688feffcb4_2, local_t2p_l2413_9752f6d49a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2413_9752f6d49a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2410_073e2042a6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2411_6b69dab564_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2412_688feffcb4_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2413_9752f6d49a_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_c13ec098d2(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bcba4e4a4b = False
def fn____npm_cache_packages_e149b34141797f1bdf_bcba4e4a4b(state, local_t2p_l2546_dce6c42f17_0, local_t2p_l2547_3033cc2a87_1, local_t2p_l2548_f7114f6555_2, local_t2p_l2549_8e839331d5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bcba4e4a4b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcba4e4a4b, unit_8919bab78af2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcba4e4a4b:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcba4e4a4b = True
    with state._heap.frame(state, (local_t2p_l2546_dce6c42f17_0, local_t2p_l2547_3033cc2a87_1, local_t2p_l2548_f7114f6555_2, local_t2p_l2549_8e839331d5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2549_8e839331d5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2546_dce6c42f17_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2547_3033cc2a87_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2548_f7114f6555_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2549_8e839331d5_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_690aca1c7f(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b51a8d9f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b51a8d9f4(state, local_t2p_l2567_2b1d7feea3_0, local_t2p_l2568_45b3acf7d9_1, local_t2p_l2569_1d1a1e4247_2, local_t2p_l2570_dcb02b1c23_3, local_t2p_l2571_ed79840e72_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b51a8d9f4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b51a8d9f4, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b51a8d9f4:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b51a8d9f4 = True
    with state._heap.frame(state, (local_t2p_l2567_2b1d7feea3_0, local_t2p_l2568_45b3acf7d9_1, local_t2p_l2569_1d1a1e4247_2, local_t2p_l2570_dcb02b1c23_3, local_t2p_l2571_ed79840e72_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2570_dcb02b1c23_3.get()
                        local_t2p_l2572_c284b25096_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2572_c284b25096_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2572_c284b25096_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2573_0f832ae1f2_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2573_0f832ae1f2_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l2572_c284b25096_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2573_0f832ae1f2_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2574_1685376ba2_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2574_1685376ba2_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2574_1685376ba2_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2572_c284b25096_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2573_0f832ae1f2_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2575_ec1aeecb31_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2575_ec1aeecb31_29)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_31 = local_t2p_l2575_ec1aeecb31_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "_ulid"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l2576_19fa634d29_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l2576_19fa634d29_36)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_38 = local_t2p_l2575_ec1aeecb31_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2576_19fa634d29_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l2577_5dbd7d6354_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l2577_5dbd7d6354_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l2577_5dbd7d6354_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l2575_ec1aeecb31_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l2576_19fa634d29_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_50 = state.global____npm_cache_packages_e149b34141797f1bdf_f30314b084.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell("ZodULID")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l2571_ed79840e72_4.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _roots.keep(_Vector([value_54, value_56], 2))
                                        local_t2p_l2578_5d88f8a45d_57 = _roots.bind(_Cell(value_57))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_59 = _roots.keep(local_t2p_l2578_5d88f8a45d_57)
                                    value_60 = value_59
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = value_62
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _roots.keep(_Vector([value_64], 1))
                            local_t2p_l2579_b61526281f_65 = _roots.bind(_Cell(value_65))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_67 = _roots.keep(local_t2p_l2579_b61526281f_65)
                        value_68 = value_67
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = value_70
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_72)
                return value_72
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_099437550e = False
def fn____npm_cache_packages_e149b34141797f1bdf_099437550e(state, local_t2p_l2597_9d3a32059e_0, local_t2p_l2598_5110a52ad7_1, local_t2p_l2599_945dfb595f_2, local_t2p_l2600_2d595c7e9d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_099437550e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_099437550e, unit_c5fed1039dd5, unit_e8e344f571d9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_099437550e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_6 as unit_e8e344f571d9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_099437550e = True
    with state._heap.frame(state, (local_t2p_l2597_9d3a32059e_0, local_t2p_l2598_5110a52ad7_1, local_t2p_l2599_945dfb595f_2, local_t2p_l2600_2d595c7e9d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2600_2d595c7e9d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2597_9d3a32059e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2598_5110a52ad7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2599_945dfb595f_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2600_2d595c7e9d_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_e8e344f571d9.fn____npm_cache_packages_e149b34141797f1bdf_bc9b73808b(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c2fa348631 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c2fa348631(state, local_t2p_l2614_64b6db43fa_0, local_t2p_l2615_2f658c6c21_1, local_t2p_l2616_97124c5666_2, local_t2p_l2617_1742403929_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c2fa348631"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2fa348631, unit_b340f7e42b41, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2fa348631:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2fa348631 = True
    with state._heap.frame(state, (local_t2p_l2614_64b6db43fa_0, local_t2p_l2615_2f658c6c21_1, local_t2p_l2616_97124c5666_2, local_t2p_l2617_1742403929_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2617_1742403929_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2614_64b6db43fa_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2615_2f658c6c21_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2616_97124c5666_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2617_1742403929_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_138881c6cc(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_adcaf5d927 = False
def fn____npm_cache_packages_e149b34141797f1bdf_adcaf5d927(state, local_t2p_l2665_801c35dd20_0, local_t2p_l2666_8a1fe421eb_1, local_t2p_l2667_ed06f3093e_2, local_t2p_l2668_88db75a495_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_adcaf5d927"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_adcaf5d927, unit_1b50368bf055, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_adcaf5d927:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_0 as unit_1b50368bf055
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_adcaf5d927 = True
    with state._heap.frame(state, (local_t2p_l2665_801c35dd20_0, local_t2p_l2666_8a1fe421eb_1, local_t2p_l2667_ed06f3093e_2, local_t2p_l2668_88db75a495_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2668_88db75a495_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2665_801c35dd20_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2666_8a1fe421eb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2667_ed06f3093e_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2668_88db75a495_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_606881b1d6(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26cb5ae3db = False
def fn____npm_cache_packages_e149b34141797f1bdf_26cb5ae3db(state, local_t2p_l2682_caff49f910_0, local_t2p_l2683_2c4d508d0a_1, local_t2p_l2684_a256f8fb03_2, local_t2p_l2685_0a225134e0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26cb5ae3db"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26cb5ae3db, unit_0afbff367454, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26cb5ae3db:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26cb5ae3db = True
    with state._heap.frame(state, (local_t2p_l2682_caff49f910_0, local_t2p_l2683_2c4d508d0a_1, local_t2p_l2684_a256f8fb03_2, local_t2p_l2685_0a225134e0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2685_0a225134e0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2682_caff49f910_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2683_2c4d508d0a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2684_a256f8fb03_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2685_0a225134e0_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_ede5452c91(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a1b04fc51 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a1b04fc51(state, local_t2p_l3128_288a314170_0, local_t2p_l3129_0def057774_1, local_t2p_l3130_8f4c83a7d4_2, local_t2p_l3131_e1b3bfe0e1_3, local_t2p_l3132_f69f176201_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a1b04fc51"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a1b04fc51, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a1b04fc51:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a1b04fc51 = True
    with state._heap.frame(state, (local_t2p_l3128_288a314170_0, local_t2p_l3129_0def057774_1, local_t2p_l3130_8f4c83a7d4_2, local_t2p_l3131_e1b3bfe0e1_3, local_t2p_l3132_f69f176201_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("$ZodCIDRv4")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l3133_a75fd1c092_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l3133_a75fd1c092_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l3133_a75fd1c092_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "init"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3134_42be3cc762_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3134_42be3cc762_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l3133_a75fd1c092_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l3134_42be3cc762_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l3135_f26e03e406_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l3135_f26e03e406_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l3135_f26e03e406_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l3133_a75fd1c092_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l3134_42be3cc762_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l3131_e1b3bfe0e1_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l3132_f69f176201_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l3136_f0667162d2_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l3136_f0667162d2_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
            except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_587fba413f.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("ZodStringFormat")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l3137_373920fb86_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l3137_373920fb86_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l3137_373920fb86_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "init"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l3138_40c572acc3_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l3138_40c572acc3_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l3137_373920fb86_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l3138_40c572acc3_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l3139_1c128a7f5b_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l3139_1c128a7f5b_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l3139_1c128a7f5b_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l3137_373920fb86_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l3138_40c572acc3_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l3131_e1b3bfe0e1_3.get()
                            value_68 = _Cell(value_67)
                            value_69 = local_t2p_l3132_f69f176201_4.get()
                            value_70 = _Cell(value_69)
                            value_71 = _Vector([value_68, value_70], 2)
                            local_t2p_l3140_e1b1d42ad3_71 = _roots.bind(_Cell(value_71))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l3140_e1b1d42ad3_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_78)
                return value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e79b6b6fa0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e79b6b6fa0(state, local_t2p_l3158_8691571d4f_0, local_t2p_l3159_1899719eaf_1, local_t2p_l3160_2ef7bd4e38_2, local_t2p_l3161_8ef69239fd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e79b6b6fa0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e79b6b6fa0, unit_56e7b1093746, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e79b6b6fa0:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_a as unit_56e7b1093746
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e79b6b6fa0 = True
    with state._heap.frame(state, (local_t2p_l3158_8691571d4f_0, local_t2p_l3159_1899719eaf_1, local_t2p_l3160_2ef7bd4e38_2, local_t2p_l3161_8ef69239fd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3161_8ef69239fd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3158_8691571d4f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3159_1899719eaf_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3161_8ef69239fd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3161_8ef69239fd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_31f424af42(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a1ee51098b = False
def fn____npm_cache_packages_e149b34141797f1bdf_a1ee51098b(state, local_t2p_l3179_b8e978b532_0, local_t2p_l3180_387094f3e4_1, local_t2p_l3181_7b1289f2a0_2, local_t2p_l3182_aa5aa39658_3, local_t2p_l3183_acf21de5dd_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a1ee51098b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1ee51098b, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1ee51098b:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1ee51098b = True
    with state._heap.frame(state, (local_t2p_l3179_b8e978b532_0, local_t2p_l3180_387094f3e4_1, local_t2p_l3181_7b1289f2a0_2, local_t2p_l3182_aa5aa39658_3, local_t2p_l3183_acf21de5dd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("$ZodBase64URL")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l3184_c8889b45c8_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l3184_c8889b45c8_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l3184_c8889b45c8_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "init"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3185_a63379f993_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3185_a63379f993_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l3184_c8889b45c8_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l3185_a63379f993_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l3186_8ceb180a2d_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l3186_8ceb180a2d_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l3186_8ceb180a2d_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l3184_c8889b45c8_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l3185_a63379f993_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l3182_aa5aa39658_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l3183_acf21de5dd_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l3187_dca8c4f939_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l3187_dca8c4f939_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
            except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_587fba413f.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("ZodStringFormat")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l3188_4fe2df96cb_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l3188_4fe2df96cb_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l3188_4fe2df96cb_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "init"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l3189_a2b5e28346_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l3189_a2b5e28346_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l3188_4fe2df96cb_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l3189_a2b5e28346_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l3190_f6a9bad66b_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l3190_f6a9bad66b_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l3190_f6a9bad66b_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l3188_4fe2df96cb_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l3189_a2b5e28346_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l3182_aa5aa39658_3.get()
                            value_68 = _Cell(value_67)
                            value_69 = local_t2p_l3183_acf21de5dd_4.get()
                            value_70 = _Cell(value_69)
                            value_71 = _Vector([value_68, value_70], 2)
                            local_t2p_l3191_8c5e46d609_71 = _roots.bind(_Cell(value_71))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l3191_8c5e46d609_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_78)
                return value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3d94843ab7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3d94843ab7(state, local_t2p_l3226_5037ae6c20_0, local_t2p_l3227_038c017f9f_1, local_t2p_l3228_178f1589fd_2, local_t2p_l3229_37f4c55120_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3d94843ab7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d94843ab7, unit_c5fed1039dd5, unit_e53d153a4575
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d94843ab7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_b as unit_e53d153a4575
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d94843ab7 = True
    with state._heap.frame(state, (local_t2p_l3226_5037ae6c20_0, local_t2p_l3227_038c017f9f_1, local_t2p_l3228_178f1589fd_2, local_t2p_l3229_37f4c55120_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3229_37f4c55120_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3226_5037ae6c20_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3227_038c017f9f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3229_37f4c55120_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3229_37f4c55120_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_3c92b2dfc9(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c37f5693c4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c37f5693c4(state, local_t2p_l3341_d35751435c_0, local_t2p_l3342_12ec423b7e_1, local_t2p_l3343_17f29730df_2, local_t2p_l3344_46a6be13f7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c37f5693c4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c37f5693c4, unit_0ff292b212bb, unit_5f1acd6a945c, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c37f5693c4:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c37f5693c4 = True
    with state._heap.frame(state, (local_t2p_l3341_d35751435c_0, local_t2p_l3342_12ec423b7e_1, local_t2p_l3343_17f29730df_2, local_t2p_l3344_46a6be13f7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("maximum")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3345_f8a30502d6_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3345_f8a30502d6_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = _Cell("exclusiveMaximum")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3346_feac028b09_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3346_feac028b09_11)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l3347_982862c29c_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l3347_982862c29c_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l3347_982862c29c_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "aggregateChecks"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l3348_9c6f42f660_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l3348_9c6f42f660_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l3347_982862c29c_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l3348_9c6f42f660_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l3349_21a39c7a33_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l3349_21a39c7a33_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l3349_21a39c7a33_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l3347_982862c29c_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l3348_9c6f42f660_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l3344_46a6be13f7_3.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l3350_cb4a3d49c2_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l3350_cb4a3d49c2_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l3351_37a63b0dd7_46 = value_46
                _roots.scopes[-1].append(local_t2p_l3351_37a63b0dd7_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l3345_f8a30502d6_7
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l3351_37a63b0dd7_46
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("maximum")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_54)
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l3346_feac028b09_11
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l3351_37a63b0dd7_46
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("exclusiveMaximum")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_62)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = _Cell("Math")
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(True)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_64, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l3352_6ac09cb387_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l3352_6ac09cb387_66)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_68 = local_t2p_l3352_6ac09cb387_66
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = "min"
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_69, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l3353_2216a74225_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l3353_2216a74225_73)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_75 = local_t2p_l3352_6ac09cb387_66
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l3353_2216a74225_73
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_76, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l3354_ea9d3c9293_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l3354_ea9d3c9293_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = local_t2p_l3354_ea9d3c9293_79
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = local_t2p_l3352_6ac09cb387_66
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = local_t2p_l3353_2216a74225_73
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l3345_f8a30502d6_7
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l3355_5d9054c667_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l3355_5d9054c667_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_91 = local_t2p_l3355_5d9054c667_89
                                value_92 = value_91.tag
                                value_93 = value_92 == 0
                                value_94 = value_93
                                if not value_93:
                                    value_95 = local_t2p_l3355_5d9054c667_89
                                    value_96 = value_95.tag
                                    value_97 = value_96 == 1
                                    value_94 = value_97
                                if value_94:
                                    value_99 = _Cell("Number")
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(True)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_99, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("POSITIVE_INFINITY")
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_102, value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_98 = value_104
                                else:
                                    value_105 = local_t2p_l3355_5d9054c667_89
                                    value_98 = value_105
                                value_106 = _roots.keep(value_98)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_108 = local_t2p_l3346_feac028b09_11
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109)
                                    _stmt_stack[-1].append(value_110)
                                    local_t2p_l3356_34d34071fc_110 = value_110
                                    _roots.scopes[-1].append(local_t2p_l3356_34d34071fc_110)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_112 = local_t2p_l3356_34d34071fc_110
                                value_113 = value_112.tag
                                value_114 = value_113 == 0
                                value_115 = value_114
                                if not value_114:
                                    value_116 = local_t2p_l3356_34d34071fc_110
                                    value_117 = value_116.tag
                                    value_118 = value_117 == 1
                                    value_115 = value_118
                                if value_115:
                                    value_120 = _Cell("Number")
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(True)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_120, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell("POSITIVE_INFINITY")
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_123, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_119 = value_125
                                else:
                                    value_126 = local_t2p_l3356_34d34071fc_110
                                    value_119 = value_126
                                value_127 = _roots.keep(value_119)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _roots.keep(_Vector([value_107, value_128], 2))
                            local_t2p_l3357_685f156751_129 = _roots.bind(_Cell(value_129))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_131 = _roots.keep(local_t2p_l3357_685f156751_129)
                        value_132 = value_131
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_82, value_84, value_86, value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = value_134
                _roots.operands[0].append(value_135)
                return value_135
            except (_Return, _Thrown) as _stmt_error:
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
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_136)
                return value_136
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7bd4ecd9f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7bd4ecd9f6(state, local_t2p_l3759_f5007a57a2_0, local_t2p_l3760_4c1e7364e8_1, local_t2p_l3761_411e1eb87f_2, local_t2p_l3762_ab3a624ebd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7bd4ecd9f6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7bd4ecd9f6, unit_a5207ceb8459, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7bd4ecd9f6:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7bd4ecd9f6 = True
    with state._heap.frame(state, (local_t2p_l3759_f5007a57a2_0, local_t2p_l3760_4c1e7364e8_1, local_t2p_l3761_411e1eb87f_2, local_t2p_l3762_ab3a624ebd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3762_ab3a624ebd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3759_f5007a57a2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3760_4c1e7364e8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3762_ab3a624ebd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_4c818069ed(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f108c36c9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f108c36c9(state, local_t2p_l3991_efba53eae9_0, local_t2p_l3992_857a8a6be4_1, local_t2p_l3993_6f50e87a91_2, local_t2p_l3994_9c532acf9c_3, local_t2p_l3995_07528b0b93_4, local_t2p_l3996_fa46208a0f_5, local_t2p_l3997_04cf8d28bd_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f108c36c9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f108c36c9, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f108c36c9:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f108c36c9 = True
    with state._heap.frame(state, (local_t2p_l3991_efba53eae9_0, local_t2p_l3992_857a8a6be4_1, local_t2p_l3993_6f50e87a91_2, local_t2p_l3994_9c532acf9c_3, local_t2p_l3995_07528b0b93_4, local_t2p_l3996_fa46208a0f_5, local_t2p_l3997_04cf8d28bd_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l3998_9b8deb3704_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l3998_9b8deb3704_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l3998_9b8deb3704_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "symbolProcessor"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l3999_ec311db76f_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l3999_ec311db76f_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l3998_9b8deb3704_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l3999_ec311db76f_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l4000_3044614cec_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l4000_3044614cec_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l4000_3044614cec_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l3998_9b8deb3704_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l3999_ec311db76f_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l3991_efba53eae9_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l3995_07528b0b93_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l3996_fa46208a0f_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l3997_04cf8d28bd_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_32, value_34, value_36, value_38], 4)
                            local_t2p_l4001_1b599e42f1_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l4001_1b599e42f1_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bd14a297c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bd14a297c2(state, local_t2p_l4146_65b59192b6_0, local_t2p_l4147_15515b1cc0_1, local_t2p_l4148_e82a84fde1_2, local_t2p_l4149_999e790ad6_3, local_t2p_l4150_0ba721710f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bd14a297c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd14a297c2, unit_c2860a9a99e2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd14a297c2:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_1 as unit_c2860a9a99e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd14a297c2 = True
    with state._heap.frame(state, (local_t2p_l4146_65b59192b6_0, local_t2p_l4147_15515b1cc0_1, local_t2p_l4148_e82a84fde1_2, local_t2p_l4149_999e790ad6_3, local_t2p_l4150_0ba721710f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4146_65b59192b6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4150_0ba721710f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4147_15515b1cc0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4148_e82a84fde1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4150_0ba721710f_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4150_0ba721710f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4150_0ba721710f_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_5419b1c964(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9985b515d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9985b515d6(state, local_t2p_l4171_68c8411e73_0, local_t2p_l4172_856d0072eb_1, local_t2p_l4173_52b6423e01_2, local_t2p_l4174_f3975c7735_3, local_t2p_l4175_535f7753a5_4, local_t2p_l4176_2c010a75e2_5, local_t2p_l4177_5b6026507c_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9985b515d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9985b515d6, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9985b515d6:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9985b515d6 = True
    with state._heap.frame(state, (local_t2p_l4171_68c8411e73_0, local_t2p_l4172_856d0072eb_1, local_t2p_l4173_52b6423e01_2, local_t2p_l4174_f3975c7735_3, local_t2p_l4175_535f7753a5_4, local_t2p_l4176_2c010a75e2_5, local_t2p_l4177_5b6026507c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l4178_84265dcc3b_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l4178_84265dcc3b_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l4178_84265dcc3b_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "neverProcessor"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l4179_ded4bc8d5d_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l4179_ded4bc8d5d_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l4178_84265dcc3b_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l4179_ded4bc8d5d_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l4180_df8b8fd982_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l4180_df8b8fd982_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l4180_df8b8fd982_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l4178_84265dcc3b_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l4179_ded4bc8d5d_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l4171_68c8411e73_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l4175_535f7753a5_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l4176_2c010a75e2_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l4177_5b6026507c_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_32, value_34, value_36, value_38], 4)
                            local_t2p_l4181_a0673abf6f_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l4181_a0673abf6f_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b4590e6a87 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b4590e6a87(state, local_t2p_l4292_f2f1684746_0, local_t2p_l4293_e9a95daf35_1, local_t2p_l4294_6c49dd3e9d_2, local_t2p_l4295_72d754f6b5_3, local_t2p_l4296_4536c748fc_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b4590e6a87"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4590e6a87, unit_a0a484c5344e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4590e6a87:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4590e6a87 = True
    with state._heap.frame(state, (local_t2p_l4292_f2f1684746_0, local_t2p_l4293_e9a95daf35_1, local_t2p_l4294_6c49dd3e9d_2, local_t2p_l4295_72d754f6b5_3, local_t2p_l4296_4536c748fc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4292_f2f1684746_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4296_4536c748fc_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4293_e9a95daf35_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4294_6c49dd3e9d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4296_4536c748fc_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4296_4536c748fc_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_a5f68def2f(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e47266a816 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e47266a816(state, local_t2p_l4338_d51f62dc48_0, local_t2p_l4339_a76bcf148f_1, local_t2p_l4340_f1f0a701ad_2, local_t2p_l4341_10865d4261_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e47266a816"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e47266a816, unit_0ff292b212bb, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e47266a816:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e47266a816 = True
    with state._heap.frame(state, (local_t2p_l4338_d51f62dc48_0, local_t2p_l4339_a76bcf148f_1, local_t2p_l4340_f1f0a701ad_2, local_t2p_l4341_10865d4261_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("maximum")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l4342_5c002719ae_7 = value_7
                _roots.scopes[-1].append(local_t2p_l4342_5c002719ae_7)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l4343_330fc9791c_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l4343_330fc9791c_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l4343_330fc9791c_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "aggregateChecks"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4344_f58ade77d7_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4344_f58ade77d7_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l4343_330fc9791c_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4344_f58ade77d7_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4345_a9096d26d2_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4345_a9096d26d2_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l4345_a9096d26d2_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4343_330fc9791c_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4344_f58ade77d7_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l4341_10865d4261_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_33], 1)
                            local_t2p_l4346_a752d5c676_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l4346_a752d5c676_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l4347_62edc0081d_42 = value_42
                _roots.scopes[-1].append(local_t2p_l4347_62edc0081d_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l4342_5c002719ae_7
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4347_62edc0081d_42
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("maximum")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l4342_5c002719ae_7
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                if value_56:
                    value_58 = _Cell("Date")
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell(True)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l4342_5c002719ae_7
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _roots.keep(_Vector([value_65], 1))
                            local_t2p_l4348_f56d93a151_66 = _roots.bind(_Cell(value_66))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l4348_f56d93a151_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_61, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_57 = value_71
                else:
                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_72)
                    value_57 = value_72
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_73)
                return value_73
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_767fc900a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_767fc900a9(state, local_t2p_l4397_fa1a301610_0, local_t2p_l4398_d58d484934_1, local_t2p_l4399_5040843cd2_2, local_t2p_l4400_f45c5dbc9a_3, local_t2p_l4401_57c725273b_4, local_t2p_l4402_077efa9bba_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_767fc900a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_767fc900a9, unit_5f1acd6a945c, unit_9afd73769868, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_767fc900a9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_767fc900a9 = True
    with state._heap.frame(state, (local_t2p_l4397_fa1a301610_0, local_t2p_l4398_d58d484934_1, local_t2p_l4399_5040843cd2_2, local_t2p_l4400_f45c5dbc9a_3, local_t2p_l4401_57c725273b_4, local_t2p_l4402_077efa9bba_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l4400_f45c5dbc9a_3.get()
                        local_t2p_l4403_74a76124b8_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l4403_74a76124b8_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l4403_74a76124b8_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "check"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l4404_ab29c744fa_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l4404_ab29c744fa_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l4403_74a76124b8_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l4404_ab29c744fa_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l4405_75c0f6c74e_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l4405_75c0f6c74e_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l4405_75c0f6c74e_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l4403_74a76124b8_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l4404_ab29c744fa_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l4406_26619f6434_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l4406_26619f6434_30)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_32 = local_t2p_l4406_26619f6434_30
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = "minLength"
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l4407_579d757210_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l4407_579d757210_37)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_39 = local_t2p_l4406_26619f6434_30
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l4407_579d757210_37
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l4408_d220908eca_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l4408_d220908eca_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = local_t2p_l4408_d220908eca_43
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l4406_26619f6434_30
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l4407_579d757210_37
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = local_t2p_l4401_57c725273b_4.get()
                                        value_52 = _Cell(value_51)
                                        value_53 = local_t2p_l4402_077efa9bba_5.get()
                                        value_54 = _Cell(value_53)
                                        value_55 = _Vector([value_52, value_54], 2)
                                        local_t2p_l4409_57a0b27358_55 = _roots.bind(_Cell(value_55))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l4409_57a0b27358_55)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l4410_1923f92988_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l4410_1923f92988_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7604964be4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7604964be4(state, local_t2p_l4652_5e8421dc63_0, local_t2p_l4653_6018952544_1, local_t2p_l4654_b9b37ee530_2, local_t2p_l4655_ce4f9be753_3, local_t2p_l4656_37fc45376d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7604964be4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7604964be4, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7604964be4:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7604964be4 = True
    with state._heap.frame(state, (local_t2p_l4652_5e8421dc63_0, local_t2p_l4653_6018952544_1, local_t2p_l4654_b9b37ee530_2, local_t2p_l4655_ce4f9be753_3, local_t2p_l4656_37fc45376d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("util")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("util")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l4657_6b0fa1b75c_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l4657_6b0fa1b75c_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l4657_6b0fa1b75c_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "safeExtend"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l4658_5428a38eae_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l4658_5428a38eae_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l4657_6b0fa1b75c_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l4658_5428a38eae_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l4659_42ab237b1c_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l4659_42ab237b1c_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l4659_42ab237b1c_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l4657_6b0fa1b75c_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l4658_5428a38eae_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l4655_ce4f9be753_3.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l4656_37fc45376d_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_32, value_34], 2)
                            local_t2p_l4660_44a857554a_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l4660_44a857554a_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fae8ee8ecc = False
def fn____npm_cache_packages_e149b34141797f1bdf_fae8ee8ecc(state, local_t2p_l4754_480b22df04_0, local_t2p_l4755_7aa3432e4d_1, local_t2p_l4756_fbf159bf75_2, local_t2p_l4757_3b8aab83e2_3, local_t2p_l4758_06e522fa6f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fae8ee8ecc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fae8ee8ecc, unit_8919bab78af2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fae8ee8ecc:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fae8ee8ecc = True
    with state._heap.frame(state, (local_t2p_l4754_480b22df04_0, local_t2p_l4755_7aa3432e4d_1, local_t2p_l4756_fbf159bf75_2, local_t2p_l4757_3b8aab83e2_3, local_t2p_l4758_06e522fa6f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4754_480b22df04_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4758_06e522fa6f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4755_7aa3432e4d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4756_fbf159bf75_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4758_06e522fa6f_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4758_06e522fa6f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4758_06e522fa6f_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_3e418be8a1(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73f0b7ba92 = False
def fn____npm_cache_packages_e149b34141797f1bdf_73f0b7ba92(state, local_t2p_l4793_540195b9e8_0, local_t2p_l4794_3555f386b6_1, local_t2p_l4795_1df9e3ce57_2, local_t2p_l4796_3728be6f79_3, local_t2p_l4797_99afa7bead_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73f0b7ba92"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73f0b7ba92, unit_b340f7e42b41, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73f0b7ba92:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73f0b7ba92 = True
    with state._heap.frame(state, (local_t2p_l4793_540195b9e8_0, local_t2p_l4794_3555f386b6_1, local_t2p_l4795_1df9e3ce57_2, local_t2p_l4796_3728be6f79_3, local_t2p_l4797_99afa7bead_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4793_540195b9e8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4797_99afa7bead_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4794_3555f386b6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4795_1df9e3ce57_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4797_99afa7bead_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4797_99afa7bead_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4797_99afa7bead_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_5670c54182(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_97af6149eb = False
def fn____npm_cache_packages_e149b34141797f1bdf_97af6149eb(state, local_t2p_l4907_db91ca009c_0, local_t2p_l4908_6ee451c835_1, local_t2p_l4909_67e1ba13dd_2, local_t2p_l4910_608496480d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97af6149eb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_97af6149eb, unit_8919bab78af2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_97af6149eb:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_97af6149eb = True
    with state._heap.frame(state, (local_t2p_l4907_db91ca009c_0, local_t2p_l4908_6ee451c835_1, local_t2p_l4909_67e1ba13dd_2, local_t2p_l4910_608496480d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4910_608496480d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4907_db91ca009c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4908_6ee451c835_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4910_608496480d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4910_608496480d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_3806a6c567(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b363431ba0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b363431ba0(state, local_t2p_l5072_ed0e9de60e_0, local_t2p_l5073_f8ae1e9f05_1, local_t2p_l5074_145c2843e1_2, local_t2p_l5075_8b65c283a6_3, local_t2p_l5076_7568308974_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b363431ba0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b363431ba0, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b363431ba0:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b363431ba0 = True
    with state._heap.frame(state, (local_t2p_l5072_ed0e9de60e_0, local_t2p_l5073_f8ae1e9f05_1, local_t2p_l5074_145c2843e1_2, local_t2p_l5075_8b65c283a6_3, local_t2p_l5076_7568308974_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l5072_ed0e9de60e_0.get()
                        local_t2p_l5077_d01226cfad_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l5077_d01226cfad_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l5077_d01226cfad_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l5078_a00e8119a8_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l5078_a00e8119a8_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l5077_d01226cfad_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l5078_a00e8119a8_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l5079_3402b8aa70_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l5079_3402b8aa70_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l5079_3402b8aa70_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l5077_d01226cfad_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l5078_a00e8119a8_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l5080_8fa58fe093_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l5080_8fa58fe093_29)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_31 = local_t2p_l5080_8fa58fe093_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "_size"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l5081_d95fe30301_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l5081_d95fe30301_36)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_38 = local_t2p_l5080_8fa58fe093_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l5081_d95fe30301_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l5082_5ab31e2fb6_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l5082_5ab31e2fb6_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l5082_5ab31e2fb6_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l5080_8fa58fe093_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l5081_d95fe30301_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = _Vector([], 0)
                                        local_t2p_l5083_30853bd967_50 = _roots.bind(_Cell(value_50))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = _roots.keep(local_t2p_l5083_30853bd967_50)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l5076_7568308974_4.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_53, value_55)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l5083_30853bd967_50)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l5084_03a290f606_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l5084_03a290f606_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_87eed1852d = False
def fn____npm_cache_packages_e149b34141797f1bdf_87eed1852d(state, local_t2p_l5181_0683362c14_0, local_t2p_l5182_a82fb0a9d1_1, local_t2p_l5183_cda5a57b8d_2, local_t2p_l5184_68b45f0c4e_3, local_t2p_l5185_9d802cc9cc_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_87eed1852d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_87eed1852d, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_87eed1852d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_87eed1852d = True
    with state._heap.frame(state, (local_t2p_l5181_0683362c14_0, local_t2p_l5182_a82fb0a9d1_1, local_t2p_l5183_cda5a57b8d_2, local_t2p_l5184_68b45f0c4e_3, local_t2p_l5185_9d802cc9cc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l5181_0683362c14_0.get()
                        local_t2p_l5186_dd601defa0_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l5186_dd601defa0_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l5186_dd601defa0_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l5187_4c43c2e9f6_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l5187_4c43c2e9f6_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l5186_dd601defa0_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l5187_4c43c2e9f6_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l5188_b5522cb2a4_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l5188_b5522cb2a4_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l5188_b5522cb2a4_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l5186_dd601defa0_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l5187_4c43c2e9f6_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l5189_b7c0a8377b_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l5189_b7c0a8377b_29)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_31 = local_t2p_l5189_b7c0a8377b_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "_maxSize"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l5190_75ced579d7_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l5190_75ced579d7_36)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_38 = local_t2p_l5189_b7c0a8377b_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l5190_75ced579d7_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l5191_45c51287ae_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l5191_45c51287ae_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l5191_45c51287ae_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l5189_b7c0a8377b_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l5190_75ced579d7_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = _Vector([], 0)
                                        local_t2p_l5192_2265e7dc08_50 = _roots.bind(_Cell(value_50))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = _roots.keep(local_t2p_l5192_2265e7dc08_50)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l5185_9d802cc9cc_4.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_53, value_55)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l5192_2265e7dc08_50)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l5193_097f94a213_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l5193_097f94a213_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f457856273 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f457856273(state, local_t2p_l5217_796286b8bf_0, local_t2p_l5218_5e18980c17_1, local_t2p_l5219_5969ed0862_2, local_t2p_l5220_125982f0a9_3, local_t2p_l5221_5c98e9fd62_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f457856273"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f457856273, unit_00eb3e0eb282, unit_0afbff367454, unit_232313f05355, unit_4d89f1d7a209, unit_56e7b1093746, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a0a484c5344e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b340f7e42b41, unit_d79bc5f7d0bd, unit_e5be3c197458, unit_e8e344f571d9, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f457856273:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_a as unit_56e7b1093746
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_6 as unit_e8e344f571d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f457856273 = True
    with state._heap.frame(state, (local_t2p_l5217_796286b8bf_0, local_t2p_l5218_5e18980c17_1, local_t2p_l5219_5969ed0862_2, local_t2p_l5220_125982f0a9_3, local_t2p_l5221_5c98e9fd62_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:1034")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_ensureDefaultMemoizer")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function _ensureDefaultMemoizer() {\n    if (!core.globalConfig.memoizer)\n        core.config({ memoizer: core.memoizer() });\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22, invoke, clone, state._function_code(unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l5222_64f7c63a9f_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l5222_64f7c63a9f_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("_ensureDefaultMemoizer")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("$ZodSet")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l5223_bcc93cdea3_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l5223_bcc93cdea3_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l5223_bcc93cdea3_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "init"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l5224_129993ed68_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l5224_129993ed68_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l5223_bcc93cdea3_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l5224_129993ed68_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l5225_cb71717580_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l5225_cb71717580_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l5225_cb71717580_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l5223_bcc93cdea3_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l5224_129993ed68_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        try:
                            value_53 = local_t2p_l5220_125982f0a9_3.get()
                            value_54 = _Cell(value_53)
                            value_55 = local_t2p_l5221_5c98e9fd62_4.get()
                            value_56 = _Cell(value_55)
                            value_57 = _Vector([value_54, value_56], 2)
                            local_t2p_l5226_36c8712c68_57 = _roots.bind(_Cell(value_57))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l5226_36c8712c68_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
            except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_f96d644f6b.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("ZodType")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l5227_170bb7d09a_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l5227_170bb7d09a_67)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = local_t2p_l5227_170bb7d09a_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "init"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l5228_221d11e8e9_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l5228_221d11e8e9_74)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_76 = local_t2p_l5227_170bb7d09a_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l5228_221d11e8e9_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l5229_36c9044df4_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l5229_36c9044df4_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l5229_36c9044df4_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l5227_170bb7d09a_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l5228_221d11e8e9_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = local_t2p_l5220_125982f0a9_3.get()
                            value_89 = _Cell(value_88)
                            value_90 = local_t2p_l5221_5c98e9fd62_4.get()
                            value_91 = _Cell(value_90)
                            value_92 = _Vector([value_89, value_91], 2)
                            local_t2p_l5230_7d05c275e4_92 = _roots.bind(_Cell(value_92))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = _roots.keep(local_t2p_l5230_7d05c275e4_92)
                        value_95 = value_94
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = value_97
            except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = local_t2p_l5220_125982f0a9_3.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("_zod")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l5231_acdd3fa113_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l5231_acdd3fa113_102)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_104 = "processJSONSchema"
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                        local_t2p_l5232_6fd09dd790_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l5232_6fd09dd790_105)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_107 = _Cell("")
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(3.0)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("(ctx, json, params) => processors.setProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l5220_125982f0a9_3.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            def value_114(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_e8e344f571d9.fn____npm_cache_packages_e149b34141797f1bdf_56ee68c605(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_115 = capture0.get()
                                    value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                                    value_117 = _Cell(value_116)
                                    return value_114(value_117)
                                return _Function(unit_e8e344f571d9.fn____npm_cache_packages_e149b34141797f1bdf_56ee68c605, invoke, clone, state._function_code(unit_e8e344f571d9.fn____npm_cache_packages_e149b34141797f1bdf_56ee68c605), (state, capture0,))
                            value_118 = _roots.keep(value_114(value_113))
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_107, value_108, value_109, value_110, value_111, value_119)
                            _stmt_stack[-1].append(value_120)
                            local_t2p_l5233_52165b229c_120 = value_120
                            _roots.scopes[-1].append(local_t2p_l5233_52165b229c_120)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_122 = local_t2p_l5231_acdd3fa113_102
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l5232_6fd09dd790_105
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l5233_52165b229c_120
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(True)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_123, value_125, value_127, value_128)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_130 = local_t2p_l5233_52165b229c_120
                        value_131 = value_130
                    value_132 = _roots.keep(value_131)
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_133 = local_t2p_l5220_125982f0a9_3.get()
                        local_t2p_l5234_532d742bf9_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l5234_532d742bf9_133)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_135 = "min"
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                        local_t2p_l5235_392057903e_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l5235_392057903e_136)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_138 = _Cell("")
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(0.0)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell("(...args) => inst.check(core._minSize(...args))")
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(False)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(True)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l5220_125982f0a9_3.get()
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            def value_145(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_52f802a126(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_146 = capture0.get()
                                    value_147 = _storage._copy_e18b50ad06c684(value_146, True)
                                    value_148 = _Cell(value_147)
                                    return value_145(value_148)
                                return _Function(unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_52f802a126, invoke, clone, state._function_code(unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_52f802a126), (state, capture0,))
                            value_149 = _roots.keep(value_145(value_144))
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_138, value_139, value_140, value_141, value_142, value_150)
                            _stmt_stack[-1].append(value_151)
                            local_t2p_l5236_4754f11e0e_151 = value_151
                            _roots.scopes[-1].append(local_t2p_l5236_4754f11e0e_151)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_153 = local_t2p_l5234_532d742bf9_133
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = local_t2p_l5235_392057903e_136
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = local_t2p_l5236_4754f11e0e_151
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(True)
                            _stmt_stack[-1].append(value_159)
                            value_160 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_154, value_156, value_158, value_159)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_161 = local_t2p_l5236_4754f11e0e_151
                        value_162 = value_161
                    value_163 = _roots.keep(value_162)
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_164 = local_t2p_l5220_125982f0a9_3.get()
                        local_t2p_l5237_2f2c920536_164 = value_164
                        _roots.scopes[-1].append(local_t2p_l5237_2f2c920536_164)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_166 = "nonempty"
                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                        local_t2p_l5238_a1956e79b0_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l5238_a1956e79b0_167)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_169 = _Cell("")
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(1.0)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell("(params) => inst.check(core._minSize(1, params))")
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(False)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(True)
                            _stmt_stack[-1].append(value_173)
                            value_174 = local_t2p_l5220_125982f0a9_3.get()
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            def value_176(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_f67b883e1d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_177 = capture0.get()
                                    value_178 = _storage._copy_e18b50ad06c684(value_177, True)
                                    value_179 = _Cell(value_178)
                                    return value_176(value_179)
                                return _Function(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_f67b883e1d, invoke, clone, state._function_code(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_f67b883e1d), (state, capture0,))
                            value_180 = _roots.keep(value_176(value_175))
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_169, value_170, value_171, value_172, value_173, value_181)
                            _stmt_stack[-1].append(value_182)
                            local_t2p_l5239_f35f3625e2_182 = value_182
                            _roots.scopes[-1].append(local_t2p_l5239_f35f3625e2_182)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_184 = local_t2p_l5237_2f2c920536_164
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = local_t2p_l5238_a1956e79b0_167
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = local_t2p_l5239_f35f3625e2_182
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell(True)
                            _stmt_stack[-1].append(value_190)
                            value_191 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_185, value_187, value_189, value_190)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_192 = local_t2p_l5239_f35f3625e2_182
                        value_193 = value_192
                    value_194 = _roots.keep(value_193)
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_195 = local_t2p_l5220_125982f0a9_3.get()
                        local_t2p_l5240_33fbf8f04d_195 = value_195
                        _roots.scopes[-1].append(local_t2p_l5240_33fbf8f04d_195)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_197 = "max"
                        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                        local_t2p_l5241_6feecf31f7_198 = value_198
                        _roots.scopes[-1].append(local_t2p_l5241_6feecf31f7_198)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_200 = _Cell("")
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell(0.0)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell("(...args) => inst.check(core._maxSize(...args))")
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(False)
                            _stmt_stack[-1].append(value_203)
                            value_204 = _Cell(True)
                            _stmt_stack[-1].append(value_204)
                            value_205 = local_t2p_l5220_125982f0a9_3.get()
                            _stmt_stack[-1].append(value_205)
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            def value_207(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_b65dee4217(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_208 = capture0.get()
                                    value_209 = _storage._copy_e18b50ad06c684(value_208, True)
                                    value_210 = _Cell(value_209)
                                    return value_207(value_210)
                                return _Function(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_b65dee4217, invoke, clone, state._function_code(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_b65dee4217), (state, capture0,))
                            value_211 = _roots.keep(value_207(value_206))
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_200, value_201, value_202, value_203, value_204, value_212)
                            _stmt_stack[-1].append(value_213)
                            local_t2p_l5242_d856c047f0_213 = value_213
                            _roots.scopes[-1].append(local_t2p_l5242_d856c047f0_213)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_215 = local_t2p_l5240_33fbf8f04d_195
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = local_t2p_l5241_6feecf31f7_198
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = local_t2p_l5242_d856c047f0_213
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell(True)
                            _stmt_stack[-1].append(value_221)
                            value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_216, value_218, value_220, value_221)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_223 = local_t2p_l5242_d856c047f0_213
                        value_224 = value_223
                    value_225 = _roots.keep(value_224)
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_226 = local_t2p_l5220_125982f0a9_3.get()
                        local_t2p_l5243_2078cbaa73_226 = value_226
                        _roots.scopes[-1].append(local_t2p_l5243_2078cbaa73_226)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_228 = "size"
                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                        local_t2p_l5244_dad36b22f8_229 = value_229
                        _roots.scopes[-1].append(local_t2p_l5244_dad36b22f8_229)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_231 = _Cell("")
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(0.0)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell("(...args) => inst.check(core._size(...args))")
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(False)
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(True)
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l5220_125982f0a9_3.get()
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            def value_238(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_cfb5b96de7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_239 = capture0.get()
                                    value_240 = _storage._copy_e18b50ad06c684(value_239, True)
                                    value_241 = _Cell(value_240)
                                    return value_238(value_241)
                                return _Function(unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_cfb5b96de7, invoke, clone, state._function_code(unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_cfb5b96de7), (state, capture0,))
                            value_242 = _roots.keep(value_238(value_237))
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_231, value_232, value_233, value_234, value_235, value_243)
                            _stmt_stack[-1].append(value_244)
                            local_t2p_l5245_c087a7c4eb_244 = value_244
                            _roots.scopes[-1].append(local_t2p_l5245_c087a7c4eb_244)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_246 = local_t2p_l5243_2078cbaa73_226
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = local_t2p_l5244_dad36b22f8_229
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = local_t2p_l5245_c087a7c4eb_244
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = _Cell(True)
                            _stmt_stack[-1].append(value_252)
                            value_253 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_247, value_249, value_251, value_252)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_254 = local_t2p_l5245_c087a7c4eb_244
                        value_255 = value_254
                    value_256 = _roots.keep(value_255)
            except (_Return, _Thrown) as _stmt_error:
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
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_257)
                return value_257
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8725cfa086 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8725cfa086(state, local_t2p_l5453_9198a008ac_0, local_t2p_l5454_191932f4b1_1, local_t2p_l5455_dc946a4fbb_2, local_t2p_l5456_c28afe2d96_3, local_t2p_l5457_aafe951648_4, local_t2p_l5458_9b118e44c2_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8725cfa086"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8725cfa086, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8725cfa086:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8725cfa086 = True
    with state._heap.frame(state, (local_t2p_l5453_9198a008ac_0, local_t2p_l5454_191932f4b1_1, local_t2p_l5455_dc946a4fbb_2, local_t2p_l5456_c28afe2d96_3, local_t2p_l5457_aafe951648_4, local_t2p_l5458_9b118e44c2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l5453_9198a008ac_0.get()
                        local_t2p_l5459_a217146d95_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l5459_a217146d95_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l5459_a217146d95_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "check"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l5460_57f1446ca0_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l5460_57f1446ca0_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l5459_a217146d95_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l5460_57f1446ca0_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l5461_009145728c_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l5461_009145728c_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l5461_009145728c_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l5459_a217146d95_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l5460_57f1446ca0_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l5462_7a254470fb_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l5462_7a254470fb_30)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_32 = local_t2p_l5462_7a254470fb_30
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = "_minSize"
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l5463_7171e24733_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l5463_7171e24733_37)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_39 = local_t2p_l5462_7a254470fb_30
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l5463_7171e24733_37
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l5464_148431f1aa_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l5464_148431f1aa_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = local_t2p_l5464_148431f1aa_43
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l5462_7a254470fb_30
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l5463_7171e24733_37
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = local_t2p_l5457_aafe951648_4.get()
                                        value_52 = _Cell(value_51)
                                        value_53 = local_t2p_l5458_9b118e44c2_5.get()
                                        value_54 = _Cell(value_53)
                                        value_55 = _Vector([value_52, value_54], 2)
                                        local_t2p_l5465_e9a78afba3_55 = _roots.bind(_Cell(value_55))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l5465_e9a78afba3_55)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l5466_ecf4f6f3d8_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l5466_ecf4f6f3d8_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_58e056ff55 = False
def fn____npm_cache_packages_e149b34141797f1bdf_58e056ff55(state, local_t2p_l5540_59b4d90a49_0, local_t2p_l5541_f5f1829c96_1, local_t2p_l5542_b41fa969a4_2, local_t2p_l5543_704b93c567_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_58e056ff55"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_58e056ff55, unit_c2860a9a99e2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_58e056ff55:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_1 as unit_c2860a9a99e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_58e056ff55 = True
    with state._heap.frame(state, (local_t2p_l5540_59b4d90a49_0, local_t2p_l5541_f5f1829c96_1, local_t2p_l5542_b41fa969a4_2, local_t2p_l5543_704b93c567_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5543_704b93c567_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5540_59b4d90a49_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5541_f5f1829c96_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5543_704b93c567_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5543_704b93c567_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_76c3c5a622(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26468a043f = False
def fn____npm_cache_packages_e149b34141797f1bdf_26468a043f(state, local_t2p_l5647_d4e8049003_0, local_t2p_l5648_1a3bf7e755_1, local_t2p_l5649_c8b5628372_2, local_t2p_l5650_f1c59628fc_3, local_t2p_l5651_629d56bf67_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26468a043f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26468a043f, unit_00eb3e0eb282, unit_1b50368bf055, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a0a484c5344e, unit_a3f5c78ce292, unit_a5207ceb8459, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26468a043f:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_0 as unit_1b50368bf055
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26468a043f = True
    with state._heap.frame(state, (local_t2p_l5647_d4e8049003_0, local_t2p_l5648_1a3bf7e755_1, local_t2p_l5649_c8b5628372_2, local_t2p_l5650_f1c59628fc_3, local_t2p_l5651_629d56bf67_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:1034")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_ensureDefaultMemoizer")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function _ensureDefaultMemoizer() {\n    if (!core.globalConfig.memoizer)\n        core.config({ memoizer: core.memoizer() });\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22, invoke, clone, state._function_code(unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l5652_7d43ce5351_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l5652_7d43ce5351_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("_ensureDefaultMemoizer")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("$ZodTransform")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l5653_dc5ecb313b_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l5653_dc5ecb313b_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l5653_dc5ecb313b_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "init"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l5654_5eb886ea7e_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l5654_5eb886ea7e_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l5653_dc5ecb313b_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l5654_5eb886ea7e_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l5655_b5e73e330f_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l5655_b5e73e330f_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l5655_b5e73e330f_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l5653_dc5ecb313b_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l5654_5eb886ea7e_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        try:
                            value_53 = local_t2p_l5650_f1c59628fc_3.get()
                            value_54 = _Cell(value_53)
                            value_55 = local_t2p_l5651_629d56bf67_4.get()
                            value_56 = _Cell(value_55)
                            value_57 = _Vector([value_54, value_56], 2)
                            local_t2p_l5656_56e1e951be_57 = _roots.bind(_Cell(value_57))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l5656_56e1e951be_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
            except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_f96d644f6b.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("ZodType")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l5657_e21418544e_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l5657_e21418544e_67)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = local_t2p_l5657_e21418544e_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "init"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l5658_62e05a2800_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l5658_62e05a2800_74)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_76 = local_t2p_l5657_e21418544e_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l5658_62e05a2800_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l5659_46da3095fc_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l5659_46da3095fc_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l5659_46da3095fc_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l5657_e21418544e_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l5658_62e05a2800_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = local_t2p_l5650_f1c59628fc_3.get()
                            value_89 = _Cell(value_88)
                            value_90 = local_t2p_l5651_629d56bf67_4.get()
                            value_91 = _Cell(value_90)
                            value_92 = _Vector([value_89, value_91], 2)
                            local_t2p_l5660_6068fb6fec_92 = _roots.bind(_Cell(value_92))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = _roots.keep(local_t2p_l5660_6068fb6fec_92)
                        value_95 = value_94
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = value_97
            except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = local_t2p_l5650_f1c59628fc_3.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("_zod")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l5661_be7456e688_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l5661_be7456e688_102)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_104 = "processJSONSchema"
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                        local_t2p_l5662_3aa52737a0_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l5662_3aa52737a0_105)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_107 = _Cell("")
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(3.0)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("(ctx, json, params) => processors.transformProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l5650_f1c59628fc_3.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            def value_114(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_91d32cebeb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_115 = capture0.get()
                                    value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                                    value_117 = _Cell(value_116)
                                    return value_114(value_117)
                                return _Function(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_91d32cebeb, invoke, clone, state._function_code(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_91d32cebeb), (state, capture0,))
                            value_118 = _roots.keep(value_114(value_113))
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_107, value_108, value_109, value_110, value_111, value_119)
                            _stmt_stack[-1].append(value_120)
                            local_t2p_l5663_7f71aa1748_120 = value_120
                            _roots.scopes[-1].append(local_t2p_l5663_7f71aa1748_120)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_122 = local_t2p_l5661_be7456e688_102
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l5662_3aa52737a0_105
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l5663_7f71aa1748_120
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(True)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_123, value_125, value_127, value_128)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_130 = local_t2p_l5663_7f71aa1748_120
                        value_131 = value_130
                    value_132 = _roots.keep(value_131)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_133 = local_t2p_l5650_f1c59628fc_3.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell("_zod")
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_134, value_135)
                        _stmt_stack[-1].append(value_136)
                        local_t2p_l5664_2cfa0b4e25_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l5664_2cfa0b4e25_136)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_138 = "parse"
                        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                        local_t2p_l5665_e62cb91f52_139 = value_139
                        _roots.scopes[-1].append(local_t2p_l5665_e62cb91f52_139)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_141 = _Cell("")
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(2.0)
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell("(payload, _ctx) => {\n        if (_ctx.direction === \"backward\") {\n            throw new core.$ZodEncodeError(inst.constructor.name);\n        }\n        payload.addIssue = (issue) => {\n            if (typeof issue === \"string\") {\n                payload.issues.push(util.issue(issue, payload.value, def));\n            }\n            else {\n                // for Zod 3 backwards compatibility\n                const _issue = issue;\n                if (_issue.fatal)\n                    _issue.continue = false;\n                _issue.code ?? (_issue.code = \"custom\");\n                if (!(\"input\" in _issue))\n                    _issue.input = payload.value;\n                _issue.inst ?? (_issue.inst = inst);\n                // _issue.continue ??= true;\n                payload.issues.push(util.issue(_issue));\n            }\n        };\n        const output = def.transform(payload.value, payload);\n        if (output instanceof Promise) {\n            return output.then((output) => {\n                payload.value = output;\n                return payload;\n            });\n        }\n        payload.value = output;\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(False)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(True)
                            _stmt_stack[-1].append(value_145)
                            value_146 = local_t2p_l5650_f1c59628fc_3.get()
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = local_t2p_l5651_629d56bf67_4.get()
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            def value_150(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_fb55697069(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_151 = capture0.get()
                                    value_152 = _storage._copy_e18b50ad06c684(value_151, True)
                                    value_153 = _Cell(value_152)
                                    value_154 = capture1.get()
                                    value_155 = _storage._copy_e18b50ad06c684(value_154, True)
                                    value_156 = _Cell(value_155)
                                    return value_150(value_153, value_156)
                                return _Function(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_fb55697069, invoke, clone, state._function_code(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_fb55697069), (state, capture0, capture1,))
                            value_157 = _roots.keep(value_150(value_147, value_149))
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_141, value_142, value_143, value_144, value_145, value_158)
                            _stmt_stack[-1].append(value_159)
                            local_t2p_l5666_cb42dfcded_159 = value_159
                            _roots.scopes[-1].append(local_t2p_l5666_cb42dfcded_159)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_161 = local_t2p_l5664_2cfa0b4e25_136
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = local_t2p_l5665_e62cb91f52_139
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = local_t2p_l5666_cb42dfcded_159
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(True)
                            _stmt_stack[-1].append(value_167)
                            value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_162, value_164, value_166, value_167)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_169 = local_t2p_l5666_cb42dfcded_159
                        value_170 = value_169
                    value_171 = _roots.keep(value_170)
            except (_Return, _Thrown) as _stmt_error:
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
                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_172)
                return value_172
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b042e039b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b042e039b2(state, local_t2p_l5691_8c6dc19734_0, local_t2p_l5692_1eca995688_1, local_t2p_l5693_1a414fd1ba_2, local_t2p_l5694_929d392ebe_3, local_t2p_l5695_28185f861b_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b042e039b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b042e039b2, unit_2e7fff15e28b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b042e039b2:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b042e039b2 = True
    with state._heap.frame(state, (local_t2p_l5691_8c6dc19734_0, local_t2p_l5692_1eca995688_1, local_t2p_l5693_1a414fd1ba_2, local_t2p_l5694_929d392ebe_3, local_t2p_l5695_28185f861b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5691_8c6dc19734_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5695_28185f861b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5692_1eca995688_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5693_1a414fd1ba_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_856a82c3b3(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9cd54419b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9cd54419b2(state, local_t2p_l5719_fb59bc1b55_0, local_t2p_l5720_0efffc9e60_1, local_t2p_l5721_a47ff63655_2, local_t2p_l5722_67c79b6fcf_3, local_t2p_l5723_15b036640d_4, local_t2p_l5724_40f57f0e77_5, local_t2p_l5725_44426f688c_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9cd54419b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cd54419b2, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cd54419b2:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cd54419b2 = True
    with state._heap.frame(state, (local_t2p_l5719_fb59bc1b55_0, local_t2p_l5720_0efffc9e60_1, local_t2p_l5721_a47ff63655_2, local_t2p_l5722_67c79b6fcf_3, local_t2p_l5723_15b036640d_4, local_t2p_l5724_40f57f0e77_5, local_t2p_l5725_44426f688c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l5726_ca97b8c932_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l5726_ca97b8c932_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l5726_ca97b8c932_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "optionalProcessor"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l5727_cc588257fc_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l5727_cc588257fc_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l5726_ca97b8c932_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5727_cc588257fc_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l5728_62d787f6c5_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l5728_62d787f6c5_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l5728_62d787f6c5_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l5726_ca97b8c932_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l5727_cc588257fc_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l5719_fb59bc1b55_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l5723_15b036640d_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l5724_40f57f0e77_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l5725_44426f688c_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_32, value_34, value_36, value_38], 4)
                            local_t2p_l5729_dc0f5e1ce0_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l5729_dc0f5e1ce0_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad331286aa = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad331286aa(state, local_t2p_l5730_171a148829_0, local_t2p_l5731_1e5275a3ff_1, local_t2p_l5732_ecdcf36550_2, local_t2p_l5733_9beea4ab5b_3, local_t2p_l5734_93e510f37d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad331286aa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad331286aa, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad331286aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad331286aa = True
    with state._heap.frame(state, (local_t2p_l5730_171a148829_0, local_t2p_l5731_1e5275a3ff_1, local_t2p_l5732_ecdcf36550_2, local_t2p_l5733_9beea4ab5b_3, local_t2p_l5734_93e510f37d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5730_171a148829_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5734_93e510f37d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5731_1e5275a3ff_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5732_ecdcf36550_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5734_93e510f37d_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5734_93e510f37d_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5734_93e510f37d_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn____npm_cache_packages_e149b34141797f1bdf_9cd54419b2(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf4a136896 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf4a136896(state, local_t2p_l5988_da93ab3b43_0, local_t2p_l5989_9b14e0ae60_1, local_t2p_l5990_6864455e70_2, local_t2p_l5991_ba1745a247_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf4a136896"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf4a136896, unit_c5fed1039dd5, unit_e5be3c197458
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf4a136896:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf4a136896 = True
    with state._heap.frame(state, (local_t2p_l5988_da93ab3b43_0, local_t2p_l5989_9b14e0ae60_1, local_t2p_l5990_6864455e70_2, local_t2p_l5991_ba1745a247_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5991_ba1745a247_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5988_da93ab3b43_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5989_9b14e0ae60_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5991_ba1745a247_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5991_ba1745a247_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_c3ffd9e8bf(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ef60b3542 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ef60b3542(state, local_t2p_l6087_a3c8c87030_0, local_t2p_l6088_c0bfaf3d3a_1, local_t2p_l6089_c8d9101957_2, local_t2p_l6090_abbbc0fe55_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ef60b3542"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ef60b3542, unit_b340f7e42b41, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ef60b3542:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ef60b3542 = True
    with state._heap.frame(state, (local_t2p_l6087_a3c8c87030_0, local_t2p_l6088_c0bfaf3d3a_1, local_t2p_l6089_c8d9101957_2, local_t2p_l6090_abbbc0fe55_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6090_abbbc0fe55_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6087_a3c8c87030_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6088_c0bfaf3d3a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6090_abbbc0fe55_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6090_abbbc0fe55_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_7f1a1c86e5(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_54532a41e8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_54532a41e8(state, local_t2p_l6143_c49a7a2b54_0, local_t2p_l6144_9758b0dc8d_1, local_t2p_l6145_405c2e9d8b_2, local_t2p_l6146_6df6ed4476_3, local_t2p_l6147_f02439ded9_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_54532a41e8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_54532a41e8, unit_00eb3e0eb282, unit_0afbff367454, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_54532a41e8:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_54532a41e8 = True
    with state._heap.frame(state, (local_t2p_l6143_c49a7a2b54_0, local_t2p_l6144_9758b0dc8d_1, local_t2p_l6145_405c2e9d8b_2, local_t2p_l6146_6df6ed4476_3, local_t2p_l6147_f02439ded9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("$ZodPipe")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l6148_1e22ae0579_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l6148_1e22ae0579_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l6148_1e22ae0579_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "init"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l6149_ff32776877_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l6149_ff32776877_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l6148_1e22ae0579_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l6149_ff32776877_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l6150_0d596886d7_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l6150_0d596886d7_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l6150_0d596886d7_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6148_1e22ae0579_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l6149_ff32776877_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l6146_6df6ed4476_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l6147_f02439ded9_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l6151_4806f7bfc0_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l6151_4806f7bfc0_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
            except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_f96d644f6b.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("ZodType")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l6152_3316fbe0cf_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l6152_3316fbe0cf_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l6152_3316fbe0cf_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "init"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l6153_b6a48bd946_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l6153_b6a48bd946_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l6152_3316fbe0cf_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l6153_b6a48bd946_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l6154_5f0abb6298_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l6154_5f0abb6298_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l6154_5f0abb6298_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l6152_3316fbe0cf_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l6153_b6a48bd946_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l6146_6df6ed4476_3.get()
                            value_68 = _Cell(value_67)
                            value_69 = local_t2p_l6147_f02439ded9_4.get()
                            value_70 = _Cell(value_69)
                            value_71 = _Vector([value_68, value_70], 2)
                            local_t2p_l6155_e420e972f6_71 = _roots.bind(_Cell(value_71))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l6155_e420e972f6_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
            except (_Return, _Thrown) as _stmt_error:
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
                        value_78 = local_t2p_l6146_6df6ed4476_3.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("_zod")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l6156_68183f923e_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l6156_68183f923e_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_83 = "processJSONSchema"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        local_t2p_l6157_8fbd56e0ae_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l6157_8fbd56e0ae_84)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_86 = _Cell("")
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(3.0)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell("(ctx, json, params) => processors.pipeProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(True)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l6146_6df6ed4476_3.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            def value_93(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_add9315df6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_94 = capture0.get()
                                    value_95 = _storage._copy_e18b50ad06c684(value_94, True)
                                    value_96 = _Cell(value_95)
                                    return value_93(value_96)
                                return _Function(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_add9315df6, invoke, clone, state._function_code(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_add9315df6), (state, capture0,))
                            value_97 = _roots.keep(value_93(value_92))
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_86, value_87, value_88, value_89, value_90, value_98)
                            _stmt_stack[-1].append(value_99)
                            local_t2p_l6158_d473dc1cbc_99 = value_99
                            _roots.scopes[-1].append(local_t2p_l6158_d473dc1cbc_99)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_101 = local_t2p_l6156_68183f923e_81
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l6157_8fbd56e0ae_84
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l6158_d473dc1cbc_99
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(True)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_102, value_104, value_106, value_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_109 = local_t2p_l6158_d473dc1cbc_99
                        value_110 = value_109
                    value_111 = _roots.keep(value_110)
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_112 = local_t2p_l6146_6df6ed4476_3.get()
                        local_t2p_l6159_8880325b87_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l6159_8880325b87_112)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_114 = "in"
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                        local_t2p_l6160_de78fdd05b_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l6160_de78fdd05b_115)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_117 = local_t2p_l6147_f02439ded9_4.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell("in")
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_118, value_119)
                            _stmt_stack[-1].append(value_120)
                            local_t2p_l6161_3c46e9e0bd_120 = value_120
                            _roots.scopes[-1].append(local_t2p_l6161_3c46e9e0bd_120)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_122 = local_t2p_l6159_8880325b87_112
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l6160_de78fdd05b_115
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l6161_3c46e9e0bd_120
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(True)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_123, value_125, value_127, value_128)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_130 = local_t2p_l6161_3c46e9e0bd_120
                        value_131 = value_130
                    value_132 = _roots.keep(value_131)
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_133 = local_t2p_l6146_6df6ed4476_3.get()
                        local_t2p_l6162_6ce971f5af_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l6162_6ce971f5af_133)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_135 = "out"
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                        local_t2p_l6163_e1f99dd4f8_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l6163_e1f99dd4f8_136)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_138 = local_t2p_l6147_f02439ded9_4.get()
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell("out")
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                            _stmt_stack[-1].append(value_141)
                            local_t2p_l6164_8ee3013b0f_141 = value_141
                            _roots.scopes[-1].append(local_t2p_l6164_8ee3013b0f_141)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_143 = local_t2p_l6162_6ce971f5af_133
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l6163_e1f99dd4f8_136
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l6164_8ee3013b0f_141
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(True)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_144, value_146, value_148, value_149)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_151 = local_t2p_l6164_8ee3013b0f_141
                        value_152 = value_151
                    value_153 = _roots.keep(value_152)
            except (_Return, _Thrown) as _stmt_error:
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
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_154)
                return value_154
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cdddae2e3d = False
def fn____npm_cache_packages_e149b34141797f1bdf_cdddae2e3d(state, local_t2p_l6287_d438ed0ec5_0, local_t2p_l6288_01495e9663_1, local_t2p_l6289_04892ac0ba_2, local_t2p_l6290_f32b233d85_3, local_t2p_l6291_139f745d81_4, local_t2p_l6292_6715c85d68_5, local_t2p_l6293_03afce3ee5_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cdddae2e3d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cdddae2e3d, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cdddae2e3d:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cdddae2e3d = True
    with state._heap.frame(state, (local_t2p_l6287_d438ed0ec5_0, local_t2p_l6288_01495e9663_1, local_t2p_l6289_04892ac0ba_2, local_t2p_l6290_f32b233d85_3, local_t2p_l6291_139f745d81_4, local_t2p_l6292_6715c85d68_5, local_t2p_l6293_03afce3ee5_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l6294_138ff861ce_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l6294_138ff861ce_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l6294_138ff861ce_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "lazyProcessor"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l6295_f19bc6184d_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l6295_f19bc6184d_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l6294_138ff861ce_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l6295_f19bc6184d_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l6296_4b21e88361_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l6296_4b21e88361_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l6296_4b21e88361_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l6294_138ff861ce_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l6295_f19bc6184d_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l6287_d438ed0ec5_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l6291_139f745d81_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l6292_6715c85d68_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l6293_03afce3ee5_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_32, value_34, value_36, value_38], 4)
                            local_t2p_l6297_46b0f957a3_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l6297_46b0f957a3_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2b286a2118 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2b286a2118(state, local_t2p_l6383_64dbe27c07_0, local_t2p_l6384_f9aa425b9c_1, local_t2p_l6385_9dc8e923cb_2, local_t2p_l6386_4e0819fcce_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b286a2118"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b286a2118, unit_a35211fef9ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b286a2118:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_9 as unit_a35211fef9ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b286a2118 = True
    with state._heap.frame(state, (local_t2p_l6383_64dbe27c07_0, local_t2p_l6384_f9aa425b9c_1, local_t2p_l6385_9dc8e923cb_2, local_t2p_l6386_4e0819fcce_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6386_4e0819fcce_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6383_64dbe27c07_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6384_f9aa425b9c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6386_4e0819fcce_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6386_4e0819fcce_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_1693da7ad8(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_32990044e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_32990044e6(state, local_t2p_l6459_8541a426dc_0, local_t2p_l6460_1f930e32f1_1, local_t2p_l6461_ba332a538a_2, local_t2p_l6462_783b6c91a8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_32990044e6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_32990044e6, unit_0afbff367454, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_32990044e6:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_32990044e6 = True
    with state._heap.frame(state, (local_t2p_l6459_8541a426dc_0, local_t2p_l6460_1f930e32f1_1, local_t2p_l6461_ba332a538a_2, local_t2p_l6462_783b6c91a8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6462_783b6c91a8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6459_8541a426dc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6460_1f930e32f1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6462_783b6c91a8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6462_783b6c91a8_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_d609bc521a(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8124aacaad = False
def fn____npm_cache_packages_e149b34141797f1bdf_8124aacaad(state, local_t2p_l6463_8aa95d2f1b_0, local_t2p_l6464_eb8ce9e1f1_1, local_t2p_l6465_b7aa5645fe_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8124aacaad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8124aacaad, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8124aacaad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8124aacaad = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = True
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_4,))
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6463_8aa95d2f1b_0, local_t2p_l6464_eb8ce9e1f1_1, local_t2p_l6465_b7aa5645fe_2, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_581ded13ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_581ded13ee(state, local_t2p_l6544_dfd4a1af93_0, local_t2p_l6545_1549f38f03_1, local_t2p_l6546_0fff4ba5ef_2, local_t2p_l6547_dcf185c969_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_581ded13ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_581ded13ee, unit_2e7fff15e28b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_581ded13ee:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_581ded13ee = True
    with state._heap.frame(state, (local_t2p_l6544_dfd4a1af93_0, local_t2p_l6545_1549f38f03_1, local_t2p_l6546_0fff4ba5ef_2, local_t2p_l6547_dcf185c969_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6545_1549f38f03_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6547_dcf185c969_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6544_dfd4a1af93_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6547_dcf185c969_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_5a2eb9e6d9(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c1fdbeec = False
def fn____npm_cache_packages_e149b34141797f1bdf_c3c1fdbeec(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c3c1fdbeec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c1fdbeec, unit_8bbb157562b1, unit_e5be3c197458
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c1fdbeec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c1fdbeec = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:14529")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("cuid")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function cuid(params) {\n    return core._cuid(ZodCUID, params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_cc1370a668(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_cc1370a668, invoke, clone, state._function_code(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_cc1370a668), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_84cbdece5d = False
def fn____npm_cache_packages_e149b34141797f1bdf_84cbdece5d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_84cbdece5d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_84cbdece5d, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_84cbdece5d:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_84cbdece5d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_92631a0c02.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a83ba34cd8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a83ba34cd8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a83ba34cd8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a83ba34cd8, unit_0afbff367454, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a83ba34cd8:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a83ba34cd8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:18548")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("jwt")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function jwt(params) {\n    return core._jwt(ZodJWT, params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_58c7ababb6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_58c7ababb6, invoke, clone, state._function_code(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_58c7ababb6), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2cbd138fb4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2cbd138fb4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2cbd138fb4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2cbd138fb4, unit_56e7b1093746, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2cbd138fb4:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_a as unit_56e7b1093746
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2cbd138fb4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:18859")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("stringFormat")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function stringFormat(format, fnOrRegex, _params = {}) {\n    return core._stringFormat(ZodCustomStringFormat, format, fnOrRegex, _params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_f7c99e9ec3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_f7c99e9ec3, invoke, clone, state._function_code(unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_f7c99e9ec3), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b56fa3e3ea = False
def fn____npm_cache_packages_e149b34141797f1bdf_b56fa3e3ea(state, local_t2p_l6704_46f5013c8e_0, local_t2p_l6705_a9ea99bc5f_1, local_t2p_l6706_dc4cecd325_2, local_t2p_l6707_4efd147c80_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b56fa3e3ea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b56fa3e3ea, unit_c5fed1039dd5, unit_e8e344f571d9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b56fa3e3ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_6 as unit_e8e344f571d9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b56fa3e3ea = True
    with state._heap.frame(state, (local_t2p_l6704_46f5013c8e_0, local_t2p_l6705_a9ea99bc5f_1, local_t2p_l6706_dc4cecd325_2, local_t2p_l6707_4efd147c80_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6705_a9ea99bc5f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6707_4efd147c80_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6704_46f5013c8e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6707_4efd147c80_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6707_4efd147c80_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e8e344f571d9.fn____npm_cache_packages_e149b34141797f1bdf_1751e62069(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83f99405ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_83f99405ba(state, local_t2p_l6716_997ced5d00_0, local_t2p_l6717_55cf8a9348_1, local_t2p_l6718_db13ba05e1_2, local_t2p_l6719_13e19d4e62_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83f99405ba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f99405ba, unit_2e7fff15e28b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f99405ba:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f99405ba = True
    with state._heap.frame(state, (local_t2p_l6716_997ced5d00_0, local_t2p_l6717_55cf8a9348_1, local_t2p_l6718_db13ba05e1_2, local_t2p_l6719_13e19d4e62_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6717_55cf8a9348_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6719_13e19d4e62_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6716_997ced5d00_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6719_13e19d4e62_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_e3a235142c(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8524ecc813 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8524ecc813(state, local_t2p_l6728_f453f63465_0, local_t2p_l6729_6d2187235c_1, local_t2p_l6730_a396e41544_2, local_t2p_l6731_e039867fe4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8524ecc813"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8524ecc813, unit_a0a484c5344e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8524ecc813:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8524ecc813 = True
    with state._heap.frame(state, (local_t2p_l6728_f453f63465_0, local_t2p_l6729_6d2187235c_1, local_t2p_l6730_a396e41544_2, local_t2p_l6731_e039867fe4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6729_6d2187235c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6731_e039867fe4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6728_f453f63465_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6731_e039867fe4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_4c255d003d(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_939a08ed52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_939a08ed52(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_939a08ed52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_939a08ed52, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_939a08ed52:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_939a08ed52 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_31f498d833.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45aefd5470 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45aefd5470(state, local_t2p_l6768_5df949002c_0, local_t2p_l6769_604e24fbb3_1, local_t2p_l6770_7d66fa8583_2, local_t2p_l6771_e94a55f86d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45aefd5470"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45aefd5470, unit_c5fed1039dd5, unit_e5be3c197458
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45aefd5470:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45aefd5470 = True
    with state._heap.frame(state, (local_t2p_l6768_5df949002c_0, local_t2p_l6769_604e24fbb3_1, local_t2p_l6770_7d66fa8583_2, local_t2p_l6771_e94a55f86d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6769_604e24fbb3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6771_e94a55f86d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6768_5df949002c_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6771_e94a55f86d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6771_e94a55f86d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_3cc7190087(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df2bab29d7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_df2bab29d7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df2bab29d7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df2bab29d7, unit_8bbb157562b1, unit_c2860a9a99e2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df2bab29d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_1 as unit_c2860a9a99e2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df2bab29d7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:31701")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("union")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function union(options, params) {\n    return new ZodUnion({\n        type: \"union\",\n        options: options,\n        ...util.normalizeParams(params),\n    });\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_1f3e21d7ec(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_1f3e21d7ec, invoke, clone, state._function_code(unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_1f3e21d7ec), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d537f0df7a = False
def fn____npm_cache_packages_e149b34141797f1bdf_d537f0df7a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d537f0df7a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d537f0df7a, unit_8bbb157562b1, unit_e5be3c197458
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d537f0df7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d537f0df7a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:35052")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("record")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function record(keyType, valueType, params) {\n    // v3-compat: z.record(valueType, params?) — defaults keyType to z.string()\n    if (!valueType || !valueType._zod) {\n        return new ZodRecord({\n            type: \"record\",\n            keyType: string(),\n            valueType: keyType,\n            ...util.normalizeParams(valueType),\n        });\n    }\n    return new ZodRecord({\n        type: \"record\",\n        keyType,\n        valueType: valueType,\n        ...util.normalizeParams(params),\n    });\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_dc240ce1a1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_dc240ce1a1, invoke, clone, state._function_code(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_dc240ce1a1), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_838514ed04 = False
def fn____npm_cache_packages_e149b34141797f1bdf_838514ed04(state, local_t2p_l6788_8d1a899eb0_0, local_t2p_l6789_c6459b6493_1, local_t2p_l6790_b871c60107_2, local_t2p_l6791_26c51cb836_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_838514ed04"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_838514ed04, unit_2e7fff15e28b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_838514ed04:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_838514ed04 = True
    with state._heap.frame(state, (local_t2p_l6788_8d1a899eb0_0, local_t2p_l6789_c6459b6493_1, local_t2p_l6790_b871c60107_2, local_t2p_l6791_26c51cb836_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6789_c6459b6493_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6791_26c51cb836_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6788_8d1a899eb0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6791_26c51cb836_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6791_26c51cb836_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6791_26c51cb836_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_d13d553bb3(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9acdb37a20 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9acdb37a20(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9acdb37a20"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9acdb37a20, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9acdb37a20:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9acdb37a20 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a7f7312ba2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d5ec37578c = False
def fn____npm_cache_packages_e149b34141797f1bdf_d5ec37578c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d5ec37578c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5ec37578c, unit_8bbb157562b1, unit_a35211fef9ef
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5ec37578c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_9 as unit_a35211fef9ef
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5ec37578c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:42926")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("optional")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function optional(innerType) {\n    return new ZodOptional({\n        type: \"optional\",\n        innerType: innerType,\n    });\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_47c1a95596(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_47c1a95596, invoke, clone, state._function_code(unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_47c1a95596), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6fb72ff20d = False
def fn____npm_cache_packages_e149b34141797f1bdf_6fb72ff20d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6fb72ff20d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fb72ff20d, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fb72ff20d:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fb72ff20d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1f408cb951.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2095652fa4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2095652fa4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2095652fa4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2095652fa4, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2095652fa4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2095652fa4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodType")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa66578209 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa66578209(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa66578209"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa66578209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa66578209:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa66578209 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodXID")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24d86dfa33 = False
def fn____npm_cache_packages_e149b34141797f1bdf_24d86dfa33(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24d86dfa33"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d86dfa33, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d86dfa33:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d86dfa33 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodJWT")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7151ff485d = False
def fn____npm_cache_packages_e149b34141797f1bdf_7151ff485d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7151ff485d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7151ff485d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7151ff485d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7151ff485d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodCatch")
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
