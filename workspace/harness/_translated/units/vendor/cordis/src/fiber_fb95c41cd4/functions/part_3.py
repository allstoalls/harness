# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf, unit_5f1acd6a945c, unit_adc6ddd27694, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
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
                value_4 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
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
                value_7 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc(state, local_t2p_l647_f7fab69391_0, local_t2p_l648_ad779565a6_1, local_t2p_l649_05842a0753_2, local_t2p_l650_18d74559bc_3, local_t2p_l651_34cfb1359f_4, local_t2p_l652_5894f26a25_5, local_t2p_l653_07b27e793e_6, local_t2p_l654_678a640f03_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc = True
    with state._heap.frame(state, (local_t2p_l647_f7fab69391_0, local_t2p_l648_ad779565a6_1, local_t2p_l649_05842a0753_2, local_t2p_l650_18d74559bc_3, local_t2p_l651_34cfb1359f_4, local_t2p_l652_5894f26a25_5, local_t2p_l653_07b27e793e_6, local_t2p_l654_678a640f03_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l649_05842a0753_2.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l655_353af15445_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l655_353af15445_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l655_353af15445_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "push"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l656_cd98ff9fb5_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l656_cd98ff9fb5_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l655_353af15445_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l656_cd98ff9fb5_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l657_7d4f4a1a81_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l657_7d4f4a1a81_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l657_7d4f4a1a81_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l655_353af15445_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l656_cd98ff9fb5_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l654_678a640f03_7.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_33], 1)
                            local_t2p_l658_63d3135f75_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l658_63d3135f75_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l648_ad779565a6_1.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_disposables")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l659_baca5b472a_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l659_baca5b472a_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = local_t2p_l659_baca5b472a_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = "delete"
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_47, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l660_4f8a1c8e3f_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l660_4f8a1c8e3f_51)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_53 = local_t2p_l659_baca5b472a_44
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l660_4f8a1c8e3f_51
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_54, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l661_e945fede9b_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l661_e945fede9b_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = local_t2p_l661_e945fede9b_57
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = local_t2p_l659_baca5b472a_44
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l660_4f8a1c8e3f_51
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    with _roots.heap.scope_context:
                        try:
                            value_65 = local_t2p_l654_678a640f03_7.get()
                            value_66 = _Cell(value_65)
                            value_67 = _Vector([value_66], 1)
                            local_t2p_l662_a458eb8ed8_67 = _roots.bind(_Cell(value_67))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_69 = _roots.keep(local_t2p_l662_a458eb8ed8_67)
                        value_70 = value_69
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_60, value_62, value_64, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l654_678a640f03_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("symbols")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("symbols")
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_77, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("effect")
                _stmt_stack[-1].append(value_82)
                value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_75, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_86)
                if value_87:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l650_18d74559bc_3.get()
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell("children")
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                                _stmt_stack[-1].append(value_93)
                                local_t2p_l663_97fcd78a94_93 = value_93
                                _roots.scopes[-1].append(local_t2p_l663_97fcd78a94_93)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_95 = local_t2p_l663_97fcd78a94_93
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = "push"
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_96, value_99)
                                _stmt_stack[-1].append(value_100)
                                local_t2p_l664_0e5f0726fa_100 = value_100
                                _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_100)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_102 = local_t2p_l663_97fcd78a94_93
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l664_0e5f0726fa_100
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_103, value_105)
                                _stmt_stack[-1].append(value_106)
                                local_t2p_l665_f03452befc_106 = value_106
                                _roots.scopes[-1].append(local_t2p_l665_f03452befc_106)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = local_t2p_l665_f03452befc_106
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = local_t2p_l663_97fcd78a94_93
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l664_0e5f0726fa_100
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l654_678a640f03_7.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_117, value_118, value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("effect")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_115, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _roots.keep(_Vector([value_126], 1))
                                    local_t2p_l666_e16dd55cc3_127 = _roots.bind(_Cell(value_127))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_129 = _roots.keep(local_t2p_l666_e16dd55cc3_127)
                                value_130 = value_129
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_109, value_111, value_113, value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = value_132
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_134)
                return value_134
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7(state, local_t2p_l701_5f794eb7c4_0, local_t2p_l702_aeca9e656a_1, local_t2p_l703_80f3c30de0_2, local_t2p_l704_98633b8250_3, local_t2p_l705_e7f5534963_4, local_t2p_l706_09657225a7_5, local_t2p_l707_808941561b_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a0a667bbea49, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7 = True
    with state._heap.frame(state, (local_t2p_l701_5f794eb7c4_0, local_t2p_l702_aeca9e656a_1, local_t2p_l703_80f3c30de0_2, local_t2p_l704_98633b8250_3, local_t2p_l705_e7f5534963_4, local_t2p_l706_09657225a7_5, local_t2p_l707_808941561b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_8 = local_t2p_l704_98633b8250_3.get()
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell("setupBarrier")
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, value_10)
                            _stmt_stack[-1].append(value_11)
                            local_t2p_l708_5e30f2c0b4_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l708_5e30f2c0b4_11)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_13 = local_t2p_l708_5e30f2c0b4_11
                        value_14 = value_13.tag
                        value_15 = value_14 == 0
                        value_16 = value_15
                        if not value_15:
                            value_17 = local_t2p_l708_5e30f2c0b4_11
                            value_18 = value_17.tag
                            value_19 = value_18 == 1
                            value_16 = value_19
                        if value_16:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = _Cell("Promise")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(True)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_25 = _Cell("")
                                            _stmt_stack[-1].append(value_25)
                                            value_26 = _Cell(2.0)
                                            _stmt_stack[-1].append(value_26)
                                            value_27 = _Cell("")
                                            _stmt_stack[-1].append(value_27)
                                            value_28 = _Cell(False)
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = _Cell(True)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = local_t2p_l701_5f794eb7c4_0.get()
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = _Cell(value_30)
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = local_t2p_l702_aeca9e656a_1.get()
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = _Cell(value_32)
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = local_t2p_l703_80f3c30de0_2.get()
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _Cell(value_34)
                                            _stmt_stack[-1].append(value_35)
                                            def value_36(capture0, capture1, capture2):
                                                def invoke(argument3, argument4, argument5, argument6):
                                                    return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                def clone():
                                                    value_37 = capture0.get()
                                                    value_38 = _Cell(value_37)
                                                    value_39 = capture1.get()
                                                    value_40 = _Cell(value_39)
                                                    value_41 = capture2.get()
                                                    value_42 = _Cell(value_41)
                                                    return value_36(value_38, value_40, value_42)
                                                return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c), (state, capture0, capture1, capture2,))
                                            value_43 = _roots.keep(value_36(value_31, value_33, value_35))
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_25, value_26, value_27, value_28, value_29, value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _roots.keep(_Vector([value_46], 1))
                                            local_t2p_l709_b1faa52625_47 = _roots.bind(_Cell(value_47))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_49 = _roots.keep(local_t2p_l709_b1faa52625_47)
                                        value_50 = value_49
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_24, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l710_4392852b6a_52 = value_52
                                    _roots.scopes[-1].append(local_t2p_l710_4392852b6a_52)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_54 = local_t2p_l704_98633b8250_3.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l710_4392852b6a_52
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_55, value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_59 = local_t2p_l710_4392852b6a_52
                                value_60 = value_59
                            value_20 = value_60
                        else:
                            value_61 = local_t2p_l708_5e30f2c0b4_11
                            value_20 = value_61
                        value_62 = _roots.keep(value_20)
                    value_63 = _roots.keep(value_62)
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l704_98633b8250_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                _stmt_stack[-1].append(value_66)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c(state, local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, local_t2p_l739_4aee615c49_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c = True
    with state._heap.frame(state, (local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, local_t2p_l739_4aee615c49_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l739_4aee615c49_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l739_4aee615c49_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("reason_18965")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l739_4aee615c49_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l737_ae3796d40f_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l738_fd51c84d26_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696(state, local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, local_t2p_l745_f8b0d923a9_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696, unit_232313f05355, unit_4d00454b338b, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696 = True
    with state._heap.frame(state, (local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, local_t2p_l745_f8b0d923a9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l745_f8b0d923a9_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l743_aba8945b7f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l746_59fb67cb5d_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l746_59fb67cb5d_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("dispose")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l745_f8b0d923a9_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l743_aba8945b7f_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l744_2ee26dfba0_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke(argument2):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        return value_28(value_30, value_32)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814), (state, capture0, capture1,))
                value_33 = _roots.keep(value_28(value_25, value_27))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_34)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67(state, local_t2p_l912_0f23a44815_0, local_t2p_l913_fad8ad5d81_1, local_t2p_l914_cc39e8f058_2, local_t2p_l915_8f4ac80bf9_3, local_t2p_l916_39a91f0ae6_4, local_t2p_l917_2f1829726b_5, local_t2p_l918_0317907e44_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67 = True
    with state._heap.frame(state, (local_t2p_l912_0f23a44815_0, local_t2p_l913_fad8ad5d81_1, local_t2p_l914_cc39e8f058_2, local_t2p_l915_8f4ac80bf9_3, local_t2p_l916_39a91f0ae6_4, local_t2p_l917_2f1829726b_5, local_t2p_l918_0317907e44_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l914_cc39e8f058_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l913_fad8ad5d81_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = _Vector([], 0)
                                local_t2p_l919_656cf0cafa_27 = _roots.bind(_Cell(value_27))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l919_656cf0cafa_27)
                            value_30 = value_29
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("dispose")
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(True)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_31, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        _roots.operands[0].append(value_34)
                        return value_34
                    except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l915_8f4ac80bf9_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l913_fad8ad5d81_1.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _roots.keep(_Vector([value_44], 1))
                        local_t2p_l920_69fd72e8f7_45 = _roots.bind(_Cell(value_45))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l920_69fd72e8f7_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("finalizeDisposal")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_38, value_40, value_49, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e(state, local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1, local_t2p_l985_b7ab385b8e_2, local_t2p_l986_7abf4359b2_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e, unit_4d00454b338b, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e = True
    with state._heap.frame(state, (local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1, local_t2p_l985_b7ab385b8e_2, local_t2p_l986_7abf4359b2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l986_7abf4359b2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_7 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell(True)
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                                        _stmt_stack[-1].append(value_9)
                                        local_t2p_l987_128bf4d0e4_9 = value_9
                                        _roots.scopes[-1].append(local_t2p_l987_128bf4d0e4_9)
                                    with _roots.heap.statement_context:
                                        value_11 = local_t2p_l987_128bf4d0e4_9
                                        value_12 = _Cell(value_11)
                                        _stmt_stack[-1].append(value_12)
                                        value_13 = "resolve"
                                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = _Cell(value_14)
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                                        _stmt_stack[-1].append(value_16)
                                        local_t2p_l988_22dce53925_16 = value_16
                                        _roots.scopes[-1].append(local_t2p_l988_22dce53925_16)
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l987_128bf4d0e4_9
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l988_22dce53925_16
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l989_7163d6439f_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l989_7163d6439f_22)
                                    value_24 = local_t2p_l989_7163d6439f_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l987_128bf4d0e4_9
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l988_22dce53925_16
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_30 = local_t2p_l983_a39571ced0_0.get()
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = _Cell(value_30)
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = _Cell(value_32)
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = _roots.keep(_Vector([value_33], 1))
                                            local_t2p_l990_71e5d6f3a1_34 = _roots.bind(_Cell(value_34))
                                        value_36 = _roots.keep(local_t2p_l990_71e5d6f3a1_34)
                                        value_37 = value_36
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = value_39
                                local_t2p_l991_c63456b38a_40 = value_40
                                _roots.scopes[-1].append(local_t2p_l991_c63456b38a_40)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_42 = local_t2p_l991_c63456b38a_40
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = "then"
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_43, value_46)
                                _stmt_stack[-1].append(value_47)
                                local_t2p_l992_84ffb169fd_47 = value_47
                                _roots.scopes[-1].append(local_t2p_l992_84ffb169fd_47)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_49 = local_t2p_l991_c63456b38a_40
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l992_84ffb169fd_47
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_52)
                                _stmt_stack[-1].append(value_53)
                                local_t2p_l993_41c02d6681_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l993_41c02d6681_53)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = local_t2p_l993_41c02d6681_53
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l991_c63456b38a_40
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l992_84ffb169fd_47
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_61 = _Cell("")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell("")
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(False)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(True)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l985_b7ab385b8e_2.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l984_4cbc439eff_1.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    def value_70(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_71 = capture0.get()
                                            value_72 = _Cell(value_71)
                                            value_73 = capture1.get()
                                            value_74 = _Cell(value_73)
                                            return value_70(value_72, value_74)
                                        return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481), (state, capture0, capture1,))
                                    value_75 = _roots.keep(value_70(value_67, value_69))
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_61, value_62, value_63, value_64, value_65, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _roots.keep(_Vector([value_78], 1))
                                    local_t2p_l994_e408dcbc06_79 = _roots.bind(_Cell(value_79))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = _roots.keep(local_t2p_l994_e408dcbc06_79)
                                value_82 = value_81
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_56, value_58, value_60, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = value_84
                        local_t2p_l995_e0740b51c7_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l995_e0740b51c7_85)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_87 = local_t2p_l995_e0740b51c7_85
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = "then"
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l996_fe74c5e2ac_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l996_fe74c5e2ac_92)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_94 = local_t2p_l995_e0740b51c7_85
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l996_fe74c5e2ac_92
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l997_2b492acdb8_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l997_2b492acdb8_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = local_t2p_l997_2b492acdb8_98
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l995_e0740b51c7_85
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l996_fe74c5e2ac_92
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_106 = local_t2p_l986_7abf4359b2_3.get()
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell("onFulfilled_21492")
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_107, value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l986_7abf4359b2_3.get()
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell("onRejected_21505")
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_112, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _roots.keep(_Vector([value_110, value_115], 2))
                            local_t2p_l998_cf72a4614e_116 = _roots.bind(_Cell(value_116))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_118 = _roots.keep(local_t2p_l998_cf72a4614e_116)
                        value_119 = value_118
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = value_121
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_123)
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = local_t2p_l986_7abf4359b2_3.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l983_a39571ced0_0.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l984_4cbc439eff_1.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l985_b7ab385b8e_2.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                def value_133(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_134 = capture0.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture1.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture2.get()
                        value_139 = _Cell(value_138)
                        return value_133(value_135, value_137, value_139)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b), (state, capture0, capture1, capture2,))
                value_140 = _roots.keep(value_133(value_128, value_130, value_132))
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_126, value_141)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59(state, local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59, unit_11ed6c08da3e, unit_232313f05355, unit_3d0c4d3b503e, unit_46d50e75275d, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_51fda80c043a, unit_5b13a77dc822, unit_5bbac5f8a3a6, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_60fbd6d9aa40, unit_73e301235121, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_adc6ddd27694, unit_ce1b27041777, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59 = True
    with state._heap.frame(state, (local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l1029_2426763fb3_3.get()
                        local_t2p_l1030_27ce635381_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1030_27ce635381_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l1030_27ce635381_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
                    if value_9:
                        value_11 = "anonymous"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_10 = value_12
                    else:
                        value_13 = local_t2p_l1030_27ce635381_5
                        value_10 = value_13
                    value_14 = _roots.keep(value_10)
                local_t2p_l1031_6529ea265b_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1031_6529ea265b_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = _Cell("disposables")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1032_ef2c76b35d_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1032_ef2c76b35d_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("disposing")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1033_2226c52d3e_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1033_2226c52d3e_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = _Cell("disposalTask")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1034_89709077ed_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1034_89709077ed_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = _Cell("dispose")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l1035_96afe2a29e_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = _Cell("meta")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l1036_fc230e2556_34 = value_34
                _roots.scopes[-1].append(local_t2p_l1036_fc230e2556_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = _Cell("runner")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(False)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l1037_810c09e7d3_38 = _roots.bind(_Cell(value_38))
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = _Cell("task")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l1038_e517f62b16_42 = value_42
                _roots.scopes[-1].append(local_t2p_l1038_e517f62b16_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = _Cell("executing")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l1039_1785849b0e_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = _Cell("resolveSetup")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l1040_4a3a623d6b_50 = value_50
                _roots.scopes[-1].append(local_t2p_l1040_4a3a623d6b_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = _Cell("rejectSetup")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l1041_ac7d1b4b58_54 = _roots.bind(_Cell(value_54))
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = _Cell("setupBarrier")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l1042_a61ab5391d_58 = value_58
                _roots.scopes[-1].append(local_t2p_l1042_a61ab5391d_58)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = _Cell("setupFailed")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                local_t2p_l1043_5ebca06a31_62 = _roots.bind(_Cell(value_62))
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = _Cell("inFlight")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l1044_8a09be45bd_66 = value_66
                _roots.scopes[-1].append(local_t2p_l1044_8a09be45bd_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = _Cell("removeWrapper")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                local_t2p_l1045_ab2d5a769b_70 = value_70
                _roots.scopes[-1].append(local_t2p_l1045_ab2d5a769b_70)
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = _Cell("waitForSetup")
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(False)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                local_t2p_l1046_8a5979f102_74 = value_74
                _roots.scopes[-1].append(local_t2p_l1046_8a5979f102_74)
            except (_Return, _Thrown) as _stmt_error:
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
                value_76 = _Cell("disposeAfter")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(False)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l1047_ebda1aa032_78 = value_78
                _roots.scopes[-1].append(local_t2p_l1047_ebda1aa032_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = _Cell("finalizeDisposal")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(False)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                local_t2p_l1048_766e164b27_82 = _roots.bind(_Cell(value_82))
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = _Cell("wrapper")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(False)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_84, value_85)
                _stmt_stack[-1].append(value_86)
                local_t2p_l1049_1a0bc7ea77_86 = value_86
                _roots.scopes[-1].append(local_t2p_l1049_1a0bc7ea77_86)
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = _Cell("disposeAsync")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(False)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                local_t2p_l1050_c6e972a369_90 = value_90
                _roots.scopes[-1].append(local_t2p_l1050_c6e972a369_90)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_92 = local_t2p_l1027_13f322c0dc_1.get()
                        local_t2p_l1051_c275c7fbfe_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l1051_c275c7fbfe_92)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l1051_c275c7fbfe_92
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = "assertLive"
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_95, value_98)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l1052_78b45c0cec_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l1052_78b45c0cec_99)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_101 = local_t2p_l1051_c275c7fbfe_92
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = local_t2p_l1052_78b45c0cec_99
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_102, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l1053_2918442e62_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l1053_2918442e62_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_107 = local_t2p_l1053_2918442e62_105
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = local_t2p_l1051_c275c7fbfe_92
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = local_t2p_l1052_78b45c0cec_99
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    with _roots.heap.scope_context:
                        try:
                            value_113 = _Vector([], 0)
                            local_t2p_l1054_6d22659b4b_113 = _roots.bind(_Cell(value_113))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = _roots.keep(local_t2p_l1054_6d22659b4b_113)
                        value_116 = value_115
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_108, value_110, value_112, value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = value_118
            except (_Return, _Thrown) as _stmt_error:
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
                value_120 = local_t2p_l1032_ef2c76b35d_18
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                with _roots.heap.scope_context:
                    try:
                        value_122 = _Vector([], 0)
                        local_t2p_l1055_c754651b30_122 = _roots.bind(_Cell(value_122))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_124 = _roots.keep(local_t2p_l1055_c754651b30_122)
                    value_125 = value_124
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_121, value_128)
            except (_Return, _Thrown) as _stmt_error:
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
                value_130 = local_t2p_l1033_2226c52d3e_22
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = False
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_134)
            except (_Return, _Thrown) as _stmt_error:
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
                value_136 = local_t2p_l1034_89709077ed_26
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_137, value_139)
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = local_t2p_l1035_96afe2a29e_30.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("dispose")
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(0.0)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(False)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(True)
                _stmt_stack[-1].append(value_147)
                value_148 = local_t2p_l1026_e9986fd524_0.get()
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = local_t2p_l1032_ef2c76b35d_18
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = local_t2p_l1033_2226c52d3e_22
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = local_t2p_l1034_89709077ed_26
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                def value_156(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_157 = capture0.get()
                        value_158 = _Cell(value_157)
                        value_159 = capture1.get()
                        value_160 = _Cell(value_159)
                        value_161 = capture2.get()
                        value_162 = _Cell(value_161)
                        value_163 = capture3.get()
                        value_164 = _Cell(value_163)
                        return value_156(value_158, value_160, value_162, value_164)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a), (state, capture0, capture1, capture2, capture3,))
                value_165 = _roots.keep(value_156(value_149, value_151, value_153, value_155))
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_143, value_144, value_145, value_146, value_147, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_142, value_168)
            except (_Return, _Thrown) as _stmt_error:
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
                value_170 = local_t2p_l1036_fc230e2556_34
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_172 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_172)
                        local_t2p_l1056_07a6cac437_172 = value_172
                        _roots.scopes[-1].append(local_t2p_l1056_07a6cac437_172)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_174 = local_t2p_l1056_07a6cac437_172
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell("label")
                        _stmt_stack[-1].append(value_176)
                        value_177 = local_t2p_l1031_6529ea265b_14
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_175, value_176, value_178)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_180 = local_t2p_l1056_07a6cac437_172
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell("children")
                        _stmt_stack[-1].append(value_182)
                        with _roots.heap.scope_context:
                            try:
                                value_183 = _Vector([], 0)
                                local_t2p_l1057_38a370793d_183 = _roots.bind(_Cell(value_183))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_185 = _roots.keep(local_t2p_l1057_38a370793d_183)
                            value_186 = value_185
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_181, value_182, value_189)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_191 = local_t2p_l1056_07a6cac437_172
                    value_192 = value_191
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_171, value_193)
            except (_Return, _Thrown) as _stmt_error:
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
                value_195 = local_t2p_l1037_810c09e7d3_38.get()
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_197 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_197)
                        local_t2p_l1058_45c2ad1b1e_197 = value_197
                        _roots.scopes[-1].append(local_t2p_l1058_45c2ad1b1e_197)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_199 = local_t2p_l1058_45c2ad1b1e_197
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell("execute")
                        _stmt_stack[-1].append(value_201)
                        value_202 = local_t2p_l1028_479a90378c_2.get()
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_200, value_201, value_203)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_205 = local_t2p_l1058_45c2ad1b1e_197
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell("epoch")
                        _stmt_stack[-1].append(value_207)
                        value_208 = True
                        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_208,))
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_206, value_207, value_210)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_212 = local_t2p_l1058_45c2ad1b1e_197
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("collect")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell("collect")
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(1.0)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell("")
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(False)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(True)
                        _stmt_stack[-1].append(value_219)
                        value_220 = local_t2p_l1026_e9986fd524_0.get()
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l1027_13f322c0dc_1.get()
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = local_t2p_l1032_ef2c76b35d_18
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = local_t2p_l1036_fc230e2556_34
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        def value_228(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6, argument7):
                                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                            def clone():
                                value_229 = capture0.get()
                                value_230 = _Cell(value_229)
                                value_231 = capture1.get()
                                value_232 = _storage._copy_e18b50ad06c684(value_231, True)
                                value_233 = _Cell(value_232)
                                value_234 = capture2.get()
                                value_235 = _Cell(value_234)
                                value_236 = capture3.get()
                                value_237 = _Cell(value_236)
                                return value_228(value_230, value_233, value_235, value_237)
                            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a), (state, capture0, capture1, capture2, capture3,))
                        value_238 = _roots.keep(value_228(value_221, value_223, value_225, value_227))
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_215, value_216, value_217, value_218, value_219, value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_213, value_214, value_241)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_243 = local_t2p_l1058_45c2ad1b1e_197
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell("getOuterStack")
                        _stmt_stack[-1].append(value_245)
                        value_246 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_249)
                        value_250 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_247, value_248, value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        with _roots.heap.scope_context:
                            try:
                                value_254 = _Vector([], 0)
                                local_t2p_l1059_28710943fe_254 = _roots.bind(_Cell(value_254))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_256 = _roots.keep(local_t2p_l1059_28710943fe_254)
                            value_257 = value_256
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(True)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_251, value_253, value_258, value_259, value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_244, value_245, value_262)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_264 = local_t2p_l1058_45c2ad1b1e_197
                    value_265 = value_264
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_196, value_266)
            except (_Return, _Thrown) as _stmt_error:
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
                value_268 = local_t2p_l1038_e517f62b16_42
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_269, value_271)
            except (_Return, _Thrown) as _stmt_error:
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
                value_273 = local_t2p_l1039_1785849b0e_46.get()
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = True
                value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_275,))
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_274, value_277)
            except (_Return, _Thrown) as _stmt_error:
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
                value_279 = local_t2p_l1040_4a3a623d6b_50
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_280, value_282)
            except (_Return, _Thrown) as _stmt_error:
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
                value_284 = local_t2p_l1041_ac7d1b4b58_54.get()
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_285, value_287)
            except (_Return, _Thrown) as _stmt_error:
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
                value_289 = local_t2p_l1042_a61ab5391d_58
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_291)
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_290, value_292)
            except (_Return, _Thrown) as _stmt_error:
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
                value_294 = local_t2p_l1043_5ebca06a31_62.get()
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = False
                value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_296,))
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_295, value_298)
            except (_Return, _Thrown) as _stmt_error:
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
                value_300 = local_t2p_l1044_8a09be45bd_66
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_301, value_303)
            except (_Return, _Thrown) as _stmt_error:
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
                value_305 = local_t2p_l1045_ab2d5a769b_70
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell("removeWrapper")
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell(0.0)
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell("")
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell(False)
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell(True)
                _stmt_stack[-1].append(value_311)
                value_312 = local_t2p_l1026_e9986fd524_0.get()
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                def value_314(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_315 = capture0.get()
                        value_316 = _Cell(value_315)
                        return value_314(value_316)
                    return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2), (state, capture0,))
                value_317 = _roots.keep(value_314(value_313))
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_307, value_308, value_309, value_310, value_311, value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_306, value_320)
            except (_Return, _Thrown) as _stmt_error:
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
                value_322 = local_t2p_l1046_8a5979f102_74
                value_323 = _Cell(value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell("waitForSetup")
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell(0.0)
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell("")
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(False)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell(True)
                _stmt_stack[-1].append(value_328)
                value_329 = local_t2p_l1026_e9986fd524_0.get()
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = local_t2p_l1040_4a3a623d6b_50
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = local_t2p_l1041_ac7d1b4b58_54.get()
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = local_t2p_l1042_a61ab5391d_58
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                def value_337(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_338 = capture0.get()
                        value_339 = _Cell(value_338)
                        value_340 = capture1.get()
                        value_341 = _Cell(value_340)
                        value_342 = capture2.get()
                        value_343 = _Cell(value_342)
                        value_344 = capture3.get()
                        value_345 = _Cell(value_344)
                        return value_337(value_339, value_341, value_343, value_345)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752), (state, capture0, capture1, capture2, capture3,))
                value_346 = _roots.keep(value_337(value_330, value_332, value_334, value_336))
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_324, value_325, value_326, value_327, value_328, value_347)
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_323, value_349)
            except (_Return, _Thrown) as _stmt_error:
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
                value_351 = local_t2p_l1047_ebda1aa032_78
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = _Cell("disposeAfter")
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(1.0)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell("")
                _stmt_stack[-1].append(value_355)
                value_356 = _Cell(False)
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(True)
                _stmt_stack[-1].append(value_357)
                value_358 = local_t2p_l1026_e9986fd524_0.get()
                _stmt_stack[-1].append(value_358)
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = local_t2p_l1035_96afe2a29e_30.get()
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                def value_362(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_363 = capture0.get()
                        value_364 = _Cell(value_363)
                        value_365 = capture1.get()
                        value_366 = _Cell(value_365)
                        return value_362(value_364, value_366)
                    return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029), (state, capture0, capture1,))
                value_367 = _roots.keep(value_362(value_359, value_361))
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_353, value_354, value_355, value_356, value_357, value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_352, value_370)
            except (_Return, _Thrown) as _stmt_error:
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
                value_372 = local_t2p_l1048_766e164b27_82.get()
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell(value_372)
                _stmt_stack[-1].append(value_373)
                value_374 = _Cell("finalizeDisposal")
                _stmt_stack[-1].append(value_374)
                value_375 = _Cell(1.0)
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell("")
                _stmt_stack[-1].append(value_376)
                value_377 = _Cell(False)
                _stmt_stack[-1].append(value_377)
                value_378 = _Cell(True)
                _stmt_stack[-1].append(value_378)
                value_379 = local_t2p_l1026_e9986fd524_0.get()
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell(value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = local_t2p_l1044_8a09be45bd_66
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = local_t2p_l1045_ab2d5a769b_70
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                def value_385(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_386 = capture0.get()
                        value_387 = _Cell(value_386)
                        value_388 = capture1.get()
                        value_389 = _Cell(value_388)
                        value_390 = capture2.get()
                        value_391 = _Cell(value_390)
                        return value_385(value_387, value_389, value_391)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba), (state, capture0, capture1, capture2,))
                value_392 = _roots.keep(value_385(value_380, value_382, value_384))
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                value_394 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_374, value_375, value_376, value_377, value_378, value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_373, value_395)
            except (_Return, _Thrown) as _stmt_error:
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
                value_397 = local_t2p_l1049_1a0bc7ea77_86
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_402)
                value_403 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_400, value_401, value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = _Cell(value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_405)
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_407 = _Cell("")
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell(0.0)
                        _stmt_stack[-1].append(value_408)
                        value_409 = _Cell("")
                        _stmt_stack[-1].append(value_409)
                        value_410 = _Cell(False)
                        _stmt_stack[-1].append(value_410)
                        value_411 = _Cell(True)
                        _stmt_stack[-1].append(value_411)
                        value_412 = local_t2p_l1026_e9986fd524_0.get()
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = local_t2p_l1035_96afe2a29e_30.get()
                        _stmt_stack[-1].append(value_414)
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = local_t2p_l1037_810c09e7d3_38.get()
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell(value_416)
                        _stmt_stack[-1].append(value_417)
                        value_418 = local_t2p_l1038_e517f62b16_42
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = local_t2p_l1039_1785849b0e_46.get()
                        _stmt_stack[-1].append(value_420)
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = local_t2p_l1043_5ebca06a31_62.get()
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = local_t2p_l1044_8a09be45bd_66
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = local_t2p_l1046_8a5979f102_74
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = local_t2p_l1047_ebda1aa032_78
                        value_429 = _Cell(value_428)
                        _stmt_stack[-1].append(value_429)
                        value_430 = local_t2p_l1048_766e164b27_82.get()
                        _stmt_stack[-1].append(value_430)
                        value_431 = _Cell(value_430)
                        _stmt_stack[-1].append(value_431)
                        def value_432(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9):
                            def invoke(argument10, argument11, argument12, argument13):
                                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, _Cell(argument10), _Cell(argument11), _Cell(argument12), _Cell(argument13))
                            def clone():
                                value_433 = capture0.get()
                                value_434 = _Cell(value_433)
                                value_435 = capture1.get()
                                value_436 = _Cell(value_435)
                                value_437 = capture2.get()
                                value_438 = _Cell(value_437)
                                value_439 = capture3.get()
                                value_440 = _Cell(value_439)
                                value_441 = capture4.get()
                                value_442 = _Cell(value_441)
                                value_443 = capture5.get()
                                value_444 = _Cell(value_443)
                                value_445 = capture6.get()
                                value_446 = _Cell(value_445)
                                value_447 = capture7.get()
                                value_448 = _Cell(value_447)
                                value_449 = capture8.get()
                                value_450 = _Cell(value_449)
                                value_451 = capture9.get()
                                value_452 = _Cell(value_451)
                                return value_432(value_434, value_436, value_438, value_440, value_442, value_444, value_446, value_448, value_450, value_452)
                            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9,))
                        value_453 = _roots.keep(value_432(value_413, value_415, value_417, value_419, value_421, value_423, value_425, value_427, value_429, value_431))
                        value_454 = _Cell(value_453)
                        _stmt_stack[-1].append(value_454)
                        value_455 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_407, value_408, value_409, value_410, value_411, value_454)
                        _stmt_stack[-1].append(value_455)
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_457)
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        value_459 = _Cell("symbols")
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell("symbols")
                        _stmt_stack[-1].append(value_460)
                        value_461 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_458, value_459, value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = _Cell("effect")
                        _stmt_stack[-1].append(value_463)
                        value_464 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_462, value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = local_t2p_l1036_fc230e2556_34
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = _Cell(value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = _roots.keep(_Vector([value_456, value_465, value_469], 3))
                        local_t2p_l1060_b52a25be5c_470 = _roots.bind(_Cell(value_470))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_472 = _roots.keep(local_t2p_l1060_b52a25be5c_470)
                    value_473 = value_472
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                value_475 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_475)
                value_476 = _Cell(True)
                _stmt_stack[-1].append(value_476)
                value_477 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_404, value_406, value_474, value_475, value_476)
                _stmt_stack[-1].append(value_477)
                value_478 = _Cell(value_477)
                _stmt_stack[-1].append(value_478)
                value_479 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_398, value_478)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_480 = state.global_vendor_cordis_src_fiber_ts_effectInertia_15fe4518b4.get()
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        value_482 = _Cell("effectInertia")
                        _stmt_stack[-1].append(value_482)
                        value_483 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_481, value_482)
                        _stmt_stack[-1].append(value_483)
                        local_t2p_l1061_5e89641294_483 = value_483
                        _roots.scopes[-1].append(local_t2p_l1061_5e89641294_483)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_485 = local_t2p_l1061_5e89641294_483
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        value_487 = "set"
                        value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_487,))
                        _stmt_stack[-1].append(value_488)
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_486, value_489)
                        _stmt_stack[-1].append(value_490)
                        local_t2p_l1062_6b4fc901c6_490 = value_490
                        _roots.scopes[-1].append(local_t2p_l1062_6b4fc901c6_490)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_492 = local_t2p_l1061_5e89641294_483
                        value_493 = _Cell(value_492)
                        _stmt_stack[-1].append(value_493)
                        value_494 = local_t2p_l1062_6b4fc901c6_490
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_493, value_495)
                        _stmt_stack[-1].append(value_496)
                        local_t2p_l1063_0832bcb60b_496 = value_496
                        _roots.scopes[-1].append(local_t2p_l1063_0832bcb60b_496)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_498 = local_t2p_l1063_0832bcb60b_496
                    value_499 = _Cell(value_498)
                    _stmt_stack[-1].append(value_499)
                    value_500 = local_t2p_l1061_5e89641294_483
                    value_501 = _Cell(value_500)
                    _stmt_stack[-1].append(value_501)
                    value_502 = local_t2p_l1062_6b4fc901c6_490
                    value_503 = _Cell(value_502)
                    _stmt_stack[-1].append(value_503)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_504 = local_t2p_l1049_1a0bc7ea77_86
                            value_505 = _Cell(value_504)
                            _stmt_stack[-1].append(value_505)
                            value_506 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_505)
                            _stmt_stack[-1].append(value_506)
                            value_507 = _Cell(value_506)
                            _stmt_stack[-1].append(value_507)
                            value_508 = _Cell("")
                            _stmt_stack[-1].append(value_508)
                            value_509 = _Cell(0.0)
                            _stmt_stack[-1].append(value_509)
                            value_510 = _Cell("")
                            _stmt_stack[-1].append(value_510)
                            value_511 = _Cell(False)
                            _stmt_stack[-1].append(value_511)
                            value_512 = _Cell(True)
                            _stmt_stack[-1].append(value_512)
                            value_513 = local_t2p_l1026_e9986fd524_0.get()
                            _stmt_stack[-1].append(value_513)
                            value_514 = _Cell(value_513)
                            _stmt_stack[-1].append(value_514)
                            value_515 = local_t2p_l1044_8a09be45bd_66
                            value_516 = _Cell(value_515)
                            _stmt_stack[-1].append(value_516)
                            def value_517(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_518 = capture0.get()
                                    value_519 = _Cell(value_518)
                                    value_520 = capture1.get()
                                    value_521 = _Cell(value_520)
                                    return value_517(value_519, value_521)
                                return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe), (state, capture0, capture1,))
                            value_522 = _roots.keep(value_517(value_514, value_516))
                            value_523 = _Cell(value_522)
                            _stmt_stack[-1].append(value_523)
                            value_524 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_508, value_509, value_510, value_511, value_512, value_523)
                            _stmt_stack[-1].append(value_524)
                            value_525 = _Cell(value_524)
                            _stmt_stack[-1].append(value_525)
                            value_526 = _roots.keep(_Vector([value_507, value_525], 2))
                            local_t2p_l1064_86bb99a3f7_526 = _roots.bind(_Cell(value_526))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_528 = _roots.keep(local_t2p_l1064_86bb99a3f7_526)
                        value_529 = value_528
                    value_530 = _Cell(value_529)
                    _stmt_stack[-1].append(value_530)
                    value_531 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_499, value_501, value_503, value_530)
                    _stmt_stack[-1].append(value_531)
                    value_532 = value_531
            except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_533 = local_t2p_l1027_13f322c0dc_1.get()
                                    _stmt_stack[-1].append(value_533)
                                    value_534 = _Cell(value_533)
                                    _stmt_stack[-1].append(value_534)
                                    value_535 = _Cell("_disposables")
                                    _stmt_stack[-1].append(value_535)
                                    value_536 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_534, value_535)
                                    _stmt_stack[-1].append(value_536)
                                    local_t2p_l1065_b6437e2bdf_536 = value_536
                                    _roots.scopes[-1].append(local_t2p_l1065_b6437e2bdf_536)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_538 = local_t2p_l1065_b6437e2bdf_536
                                    value_539 = _Cell(value_538)
                                    _stmt_stack[-1].append(value_539)
                                    value_540 = "push"
                                    value_541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_540,))
                                    _stmt_stack[-1].append(value_541)
                                    value_542 = _Cell(value_541)
                                    _stmt_stack[-1].append(value_542)
                                    value_543 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_539, value_542)
                                    _stmt_stack[-1].append(value_543)
                                    local_t2p_l1066_a9cef2f0ee_543 = value_543
                                    _roots.scopes[-1].append(local_t2p_l1066_a9cef2f0ee_543)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_545 = local_t2p_l1065_b6437e2bdf_536
                                    value_546 = _Cell(value_545)
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = local_t2p_l1066_a9cef2f0ee_543
                                    value_548 = _Cell(value_547)
                                    _stmt_stack[-1].append(value_548)
                                    value_549 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_546, value_548)
                                    _stmt_stack[-1].append(value_549)
                                    local_t2p_l1067_c3e4b71e2a_549 = value_549
                                    _roots.scopes[-1].append(local_t2p_l1067_c3e4b71e2a_549)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_551 = local_t2p_l1067_c3e4b71e2a_549
                                value_552 = _Cell(value_551)
                                _stmt_stack[-1].append(value_552)
                                value_553 = local_t2p_l1065_b6437e2bdf_536
                                value_554 = _Cell(value_553)
                                _stmt_stack[-1].append(value_554)
                                value_555 = local_t2p_l1066_a9cef2f0ee_543
                                value_556 = _Cell(value_555)
                                _stmt_stack[-1].append(value_556)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_557 = local_t2p_l1049_1a0bc7ea77_86
                                        value_558 = _Cell(value_557)
                                        _stmt_stack[-1].append(value_558)
                                        value_559 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_558)
                                        _stmt_stack[-1].append(value_559)
                                        value_560 = _Cell(value_559)
                                        _stmt_stack[-1].append(value_560)
                                        value_561 = _roots.keep(_Vector([value_560], 1))
                                        local_t2p_l1068_9c6f4a6a20_561 = _roots.bind(_Cell(value_561))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_563 = _roots.keep(local_t2p_l1068_9c6f4a6a20_561)
                                    value_564 = value_563
                                value_565 = _Cell(value_564)
                                _stmt_stack[-1].append(value_565)
                                value_566 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_552, value_554, value_556, value_565)
                                _stmt_stack[-1].append(value_566)
                                value_567 = value_566
                            local_t2p_l1069_35e641afb9_567 = value_567
                            _roots.scopes[-1].append(local_t2p_l1069_35e641afb9_567)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_569 = local_t2p_l1045_ab2d5a769b_70
                            value_570 = _Cell(value_569)
                            _stmt_stack[-1].append(value_570)
                            value_571 = local_t2p_l1069_35e641afb9_567
                            value_572 = _Cell(value_571)
                            _stmt_stack[-1].append(value_572)
                            value_573 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_570, value_572)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_574 = local_t2p_l1069_35e641afb9_567
                        value_575 = value_574
                    value_576 = _roots.keep(value_575)
            except (_Return, _Thrown) as _stmt_error:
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
                value_577 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_579():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_580 = local_t2p_l1027_13f322c0dc_1.get()
                                                    local_t2p_l1070_222e61ecf2_580 = value_580
                                                    _roots.scopes[-1].append(local_t2p_l1070_222e61ecf2_580)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_582 = local_t2p_l1070_222e61ecf2_580
                                                    value_583 = _Cell(value_582)
                                                    _stmt_stack[-1].append(value_583)
                                                    value_584 = "_execute"
                                                    value_585 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_584,))
                                                    _stmt_stack[-1].append(value_585)
                                                    value_586 = _Cell(value_585)
                                                    _stmt_stack[-1].append(value_586)
                                                    value_587 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_583, value_586)
                                                    _stmt_stack[-1].append(value_587)
                                                    local_t2p_l1071_f0f9021633_587 = value_587
                                                    _roots.scopes[-1].append(local_t2p_l1071_f0f9021633_587)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_589 = local_t2p_l1070_222e61ecf2_580
                                                    value_590 = _Cell(value_589)
                                                    _stmt_stack[-1].append(value_590)
                                                    value_591 = local_t2p_l1071_f0f9021633_587
                                                    value_592 = _Cell(value_591)
                                                    _stmt_stack[-1].append(value_592)
                                                    value_593 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_590, value_592)
                                                    _stmt_stack[-1].append(value_593)
                                                    local_t2p_l1072_381d99d455_593 = value_593
                                                    _roots.scopes[-1].append(local_t2p_l1072_381d99d455_593)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_595 = local_t2p_l1072_381d99d455_593
                                                value_596 = _Cell(value_595)
                                                _stmt_stack[-1].append(value_596)
                                                value_597 = local_t2p_l1070_222e61ecf2_580
                                                value_598 = _Cell(value_597)
                                                _stmt_stack[-1].append(value_598)
                                                value_599 = local_t2p_l1071_f0f9021633_587
                                                value_600 = _Cell(value_599)
                                                _stmt_stack[-1].append(value_600)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_601 = local_t2p_l1037_810c09e7d3_38.get()
                                                        _stmt_stack[-1].append(value_601)
                                                        value_602 = _Cell(value_601)
                                                        _stmt_stack[-1].append(value_602)
                                                        value_603 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_602)
                                                        _stmt_stack[-1].append(value_603)
                                                        value_604 = _Cell(value_603)
                                                        _stmt_stack[-1].append(value_604)
                                                        value_605 = _roots.keep(_Vector([value_604], 1))
                                                        local_t2p_l1073_d3f4cd62d8_605 = _roots.bind(_Cell(value_605))
                                                    value_607 = _roots.keep(local_t2p_l1073_d3f4cd62d8_605)
                                                    value_608 = value_607
                                                value_609 = _Cell(value_608)
                                                _stmt_stack[-1].append(value_609)
                                                value_610 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_596, value_598, value_600, value_609)
                                                _stmt_stack[-1].append(value_610)
                                                value_611 = value_610
                                            return value_611
                                        value_612 = _roots.keep(value_579())
                                        local_t2p_l1074_a84142884e_612 = value_612
                                        _roots.scopes[-1].append(local_t2p_l1074_a84142884e_612)
                                    _stmt_stack.append([])
                                    try:
                                        value_614 = local_t2p_l1038_e517f62b16_42
                                        value_615 = _Cell(value_614)
                                        _stmt_stack[-1].append(value_615)
                                        value_616 = local_t2p_l1074_a84142884e_612
                                        value_617 = _Cell(value_616)
                                        _stmt_stack[-1].append(value_617)
                                        value_618 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_615, value_617)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_619 = local_t2p_l1074_a84142884e_612
                                    value_620 = value_619
                                value_621 = _roots.keep(value_620)
                    except _Thrown as value_578:
                        if value_578.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1075_ffeb29e619_621 = _roots.bind(_Cell(value_578.value))
                                _stmt_stack.append([])
                                try:
                                    value_623 = _Cell("cleanup")
                                    _stmt_stack[-1].append(value_623)
                                    value_624 = _Cell(True)
                                    _stmt_stack[-1].append(value_624)
                                    value_625 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_623, value_624)
                                    _stmt_stack[-1].append(value_625)
                                    local_t2p_l1076_f52cbb6b74_625 = _roots.bind(_Cell(value_625))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        def value_627():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_628 = False
                                                    value_629 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_628,))
                                                    local_t2p_l1077_62f6da52b6_629 = value_629
                                                    _roots.scopes[-1].append(local_t2p_l1077_62f6da52b6_629)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_631 = local_t2p_l1039_1785849b0e_46.get()
                                                    _stmt_stack[-1].append(value_631)
                                                    value_632 = _Cell(value_631)
                                                    _stmt_stack[-1].append(value_632)
                                                    value_633 = local_t2p_l1077_62f6da52b6_629
                                                    value_634 = _Cell(value_633)
                                                    _stmt_stack[-1].append(value_634)
                                                    value_635 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_632, value_634)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_636 = local_t2p_l1077_62f6da52b6_629
                                                value_637 = value_636
                                            return value_637
                                        value_638 = _roots.keep(value_627())
                                        value_639 = value_638
                                except (_Return, _Thrown) as _stmt_error:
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
                                        def value_640():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_641 = True
                                                    value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_641,))
                                                    local_t2p_l1078_67d9741ce8_642 = value_642
                                                    _roots.scopes[-1].append(local_t2p_l1078_67d9741ce8_642)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_644 = local_t2p_l1043_5ebca06a31_62.get()
                                                    _stmt_stack[-1].append(value_644)
                                                    value_645 = _Cell(value_644)
                                                    _stmt_stack[-1].append(value_645)
                                                    value_646 = local_t2p_l1078_67d9741ce8_642
                                                    value_647 = _Cell(value_646)
                                                    _stmt_stack[-1].append(value_647)
                                                    value_648 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_645, value_647)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_649 = local_t2p_l1078_67d9741ce8_642
                                                value_650 = value_649
                                            return value_650
                                        value_651 = _roots.keep(value_640())
                                        value_652 = value_651
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_653 = local_t2p_l1037_810c09e7d3_38.get()
                                            _stmt_stack[-1].append(value_653)
                                            value_654 = _Cell(value_653)
                                            _stmt_stack[-1].append(value_654)
                                            value_655 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_654)
                                            _stmt_stack[-1].append(value_655)
                                            local_t2p_l1079_9cc8432b89_655 = _roots.bind(_Cell(value_655))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_657 = "epoch"
                                            value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_657,))
                                            local_t2p_l1080_1e6d6bb388_658 = _roots.bind(_Cell(value_658))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_660():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_661 = False
                                                    value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_661,))
                                                    local_t2p_l1081_3a73078b19_662 = value_662
                                                    _roots.scopes[-1].append(local_t2p_l1081_3a73078b19_662)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_664 = local_t2p_l1079_9cc8432b89_655.get()
                                                    _stmt_stack[-1].append(value_664)
                                                    value_665 = _Cell(value_664)
                                                    _stmt_stack[-1].append(value_665)
                                                    value_666 = local_t2p_l1080_1e6d6bb388_658.get()
                                                    _stmt_stack[-1].append(value_666)
                                                    value_667 = _Cell(value_666)
                                                    _stmt_stack[-1].append(value_667)
                                                    value_668 = local_t2p_l1081_3a73078b19_662
                                                    value_669 = _Cell(value_668)
                                                    _stmt_stack[-1].append(value_669)
                                                    value_670 = _Cell(True)
                                                    _stmt_stack[-1].append(value_670)
                                                    value_671 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_665, value_667, value_669, value_670)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_672 = local_t2p_l1081_3a73078b19_662
                                                value_673 = value_672
                                            return value_673
                                        value_674 = _roots.keep(value_660())
                                        value_675 = value_674
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_676 = local_t2p_l1076_f52cbb6b74_625.get()
                                    _stmt_stack[-1].append(value_676)
                                    value_677 = _Cell(value_676)
                                    _stmt_stack[-1].append(value_677)
                                    value_678 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_678)
                                    value_679 = _Cell(value_678)
                                    _stmt_stack[-1].append(value_679)
                                    value_680 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_677, value_679)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_681 = None
                                    try:
                                        try:
                                            def value_683():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_684 = local_t2p_l1048_766e164b27_82.get()
                                                                _stmt_stack[-1].append(value_684)
                                                                value_685 = _Cell(value_684)
                                                                _stmt_stack[-1].append(value_685)
                                                                value_686 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_685)
                                                                _stmt_stack[-1].append(value_686)
                                                                value_687 = _Cell(value_686)
                                                                _stmt_stack[-1].append(value_687)
                                                                value_688 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_688)
                                                                value_689 = _Cell(value_688)
                                                                _stmt_stack[-1].append(value_689)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_690 = local_t2p_l1035_96afe2a29e_30.get()
                                                                        _stmt_stack[-1].append(value_690)
                                                                        value_691 = _Cell(value_690)
                                                                        _stmt_stack[-1].append(value_691)
                                                                        value_692 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_691)
                                                                        _stmt_stack[-1].append(value_692)
                                                                        value_693 = _Cell(value_692)
                                                                        _stmt_stack[-1].append(value_693)
                                                                        value_694 = _roots.keep(_Vector([value_693], 1))
                                                                        local_t2p_l1082_f5e6d694dc_694 = _roots.bind(_Cell(value_694))
                                                                    value_696 = _roots.keep(local_t2p_l1082_f5e6d694dc_694)
                                                                    value_697 = value_696
                                                                value_698 = _Cell(value_697)
                                                                _stmt_stack[-1].append(value_698)
                                                                value_699 = _Cell("finalizeDisposal")
                                                                _stmt_stack[-1].append(value_699)
                                                                value_700 = _Cell(True)
                                                                _stmt_stack[-1].append(value_700)
                                                                value_701 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_687, value_689, value_698, value_699, value_700)
                                                                _stmt_stack[-1].append(value_701)
                                                                local_t2p_l1083_5432959034_701 = value_701
                                                                _roots.scopes[-1].append(local_t2p_l1083_5432959034_701)
                                                            with _roots.heap.statement_context:
                                                                value_703 = local_t2p_l1076_f52cbb6b74_625.get()
                                                                _stmt_stack[-1].append(value_703)
                                                                value_704 = _Cell(value_703)
                                                                _stmt_stack[-1].append(value_704)
                                                                value_705 = local_t2p_l1083_5432959034_701
                                                                value_706 = _Cell(value_705)
                                                                _stmt_stack[-1].append(value_706)
                                                                value_707 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_704, value_706)
                                                            value_708 = local_t2p_l1083_5432959034_701
                                                            value_709 = value_708
                                                        value_710 = _roots.keep(value_709)
                                            value_683()
                                        except _Thrown as value_682:
                                            raise
                                    except BaseException as value_682:
                                        value_681 = value_682
                                    if not isinstance(value_681, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_681):
                                                def value_711():
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_712 = local_t2p_l1041_ac7d1b4b58_54.get()
                                                                _stmt_stack[-1].append(value_712)
                                                                value_713 = _Cell(value_712)
                                                                _stmt_stack[-1].append(value_713)
                                                                value_714 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_713)
                                                                _stmt_stack[-1].append(value_714)
                                                                local_t2p_l1084_e30b5e190e_714 = value_714
                                                                _roots.scopes[-1].append(local_t2p_l1084_e30b5e190e_714)
                                                            value_716 = local_t2p_l1084_e30b5e190e_714
                                                            value_717 = value_716.tag
                                                            value_718 = value_717 == 0
                                                            value_719 = value_718
                                                            if not value_718:
                                                                value_720 = local_t2p_l1084_e30b5e190e_714
                                                                value_721 = value_720.tag
                                                                value_722 = value_721 == 1
                                                                value_719 = value_722
                                                            if value_719:
                                                                value_724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_724)
                                                                value_723 = value_724
                                                            else:
                                                                value_725 = local_t2p_l1084_e30b5e190e_714
                                                                value_726 = _Cell(value_725)
                                                                _stmt_stack[-1].append(value_726)
                                                                value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_727)
                                                                value_728 = _Cell(value_727)
                                                                _stmt_stack[-1].append(value_728)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_729 = local_t2p_l1075_ffeb29e619_621.get()
                                                                        value_730 = _Cell(value_729)
                                                                        value_731 = _Vector([value_730], 1)
                                                                        local_t2p_l1085_1218bcd9c5_731 = _roots.bind(_Cell(value_731))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_733 = _roots.keep(local_t2p_l1085_1218bcd9c5_731)
                                                                    value_734 = value_733
                                                                value_735 = _Cell(value_734)
                                                                _stmt_stack[-1].append(value_735)
                                                                value_736 = _Cell("rejectSetup")
                                                                _stmt_stack[-1].append(value_736)
                                                                value_737 = _Cell(True)
                                                                _stmt_stack[-1].append(value_737)
                                                                value_738 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_726, value_728, value_735, value_736, value_737)
                                                                _stmt_stack[-1].append(value_738)
                                                                value_723 = value_738
                                                            value_739 = _roots.keep(value_723)
                                                value_711()
                                        except BaseException as value_682:
                                            value_681 = value_682
                                    if value_681 is not None:
                                        raise value_681
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_740 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                            _stmt_stack[-1].append(value_740)
                                            value_741 = _Cell(value_740)
                                            _stmt_stack[-1].append(value_741)
                                            value_742 = _Cell("isObject")
                                            _stmt_stack[-1].append(value_742)
                                            value_743 = _Cell("isObject")
                                            _stmt_stack[-1].append(value_743)
                                            value_744 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_741, value_742, value_743)
                                            _stmt_stack[-1].append(value_744)
                                            value_745 = _Cell(value_744)
                                            _stmt_stack[-1].append(value_745)
                                            value_746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_746)
                                            value_747 = _Cell(value_746)
                                            _stmt_stack[-1].append(value_747)
                                            def value_748():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_749 = local_t2p_l1076_f52cbb6b74_625.get()
                                                        _stmt_stack[-1].append(value_749)
                                                        value_750 = _Cell(value_749)
                                                        _stmt_stack[-1].append(value_750)
                                                        value_751 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_750)
                                                        _stmt_stack[-1].append(value_751)
                                                        value_752 = _Cell(value_751)
                                                        _stmt_stack[-1].append(value_752)
                                                        value_753 = _roots.keep(_Vector([value_752], 1))
                                                        local_t2p_l1086_57a3be4a1d_753 = _roots.bind(_Cell(value_753))
                                                    value_755 = _roots.keep(local_t2p_l1086_57a3be4a1d_753)
                                                    value_756 = value_755
                                                return value_756
                                            value_757 = _roots.keep(value_748())
                                            value_758 = _Cell(value_757)
                                            _stmt_stack[-1].append(value_758)
                                            value_759 = _Cell("isObject")
                                            _stmt_stack[-1].append(value_759)
                                            value_760 = _Cell(True)
                                            _stmt_stack[-1].append(value_760)
                                            value_761 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_745, value_747, value_758, value_759, value_760)
                                            _stmt_stack[-1].append(value_761)
                                            local_t2p_l1087_3316335c97_761 = value_761
                                            _roots.scopes[-1].append(local_t2p_l1087_3316335c97_761)
                                        value_763 = local_t2p_l1087_3316335c97_761
                                        value_764 = _Cell(value_763)
                                        _stmt_stack[-1].append(value_764)
                                        value_765 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_764)
                                        if value_765:
                                            value_767 = local_t2p_l1076_f52cbb6b74_625.get()
                                            _stmt_stack[-1].append(value_767)
                                            value_768 = _Cell(value_767)
                                            _stmt_stack[-1].append(value_768)
                                            value_769 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_768)
                                            _stmt_stack[-1].append(value_769)
                                            value_770 = _Cell(value_769)
                                            _stmt_stack[-1].append(value_770)
                                            value_771 = "then"
                                            value_772 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_771,))
                                            _stmt_stack[-1].append(value_772)
                                            value_773 = _Cell(value_772)
                                            _stmt_stack[-1].append(value_773)
                                            value_774 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_770, value_773)
                                            value_775 = value_774
                                            value_776 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_775,))
                                            _stmt_stack[-1].append(value_776)
                                            value_766 = value_776
                                        else:
                                            value_777 = local_t2p_l1087_3316335c97_761
                                            value_766 = value_777
                                        value_778 = _roots.keep(value_766)
                                    value_779 = _Cell(value_778)
                                    _stmt_stack[-1].append(value_779)
                                    value_780 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_779)
                                    if value_780:
                                        def value_781():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_782 = local_t2p_l1076_f52cbb6b74_625.get()
                                                        _stmt_stack[-1].append(value_782)
                                                        value_783 = _Cell(value_782)
                                                        _stmt_stack[-1].append(value_783)
                                                        value_784 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_783)
                                                        _stmt_stack[-1].append(value_784)
                                                        local_t2p_l1088_6ec90a5108_784 = value_784
                                                        _roots.scopes[-1].append(local_t2p_l1088_6ec90a5108_784)
                                                    with _roots.heap.statement_context:
                                                        value_786 = local_t2p_l1088_6ec90a5108_784
                                                        value_787 = _Cell(value_786)
                                                        _stmt_stack[-1].append(value_787)
                                                        value_788 = "catch"
                                                        value_789 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_788,))
                                                        _stmt_stack[-1].append(value_789)
                                                        value_790 = _Cell(value_789)
                                                        _stmt_stack[-1].append(value_790)
                                                        value_791 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_787, value_790)
                                                        _stmt_stack[-1].append(value_791)
                                                        local_t2p_l1089_a8052eb324_791 = value_791
                                                        _roots.scopes[-1].append(local_t2p_l1089_a8052eb324_791)
                                                    with _roots.heap.statement_context:
                                                        value_793 = local_t2p_l1088_6ec90a5108_784
                                                        value_794 = _Cell(value_793)
                                                        _stmt_stack[-1].append(value_794)
                                                        value_795 = local_t2p_l1089_a8052eb324_791
                                                        value_796 = _Cell(value_795)
                                                        _stmt_stack[-1].append(value_796)
                                                        value_797 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_794, value_796)
                                                        _stmt_stack[-1].append(value_797)
                                                        local_t2p_l1090_04032e6ced_797 = value_797
                                                        _roots.scopes[-1].append(local_t2p_l1090_04032e6ced_797)
                                                    value_799 = local_t2p_l1090_04032e6ced_797
                                                    value_800 = _Cell(value_799)
                                                    _stmt_stack[-1].append(value_800)
                                                    value_801 = local_t2p_l1088_6ec90a5108_784
                                                    value_802 = _Cell(value_801)
                                                    _stmt_stack[-1].append(value_802)
                                                    value_803 = local_t2p_l1089_a8052eb324_791
                                                    value_804 = _Cell(value_803)
                                                    _stmt_stack[-1].append(value_804)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_805 = _Cell("")
                                                            _stmt_stack[-1].append(value_805)
                                                            value_806 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_806)
                                                            value_807 = _Cell("")
                                                            _stmt_stack[-1].append(value_807)
                                                            value_808 = _Cell(False)
                                                            _stmt_stack[-1].append(value_808)
                                                            value_809 = _Cell(True)
                                                            _stmt_stack[-1].append(value_809)
                                                            value_810 = local_t2p_l1026_e9986fd524_0.get()
                                                            _stmt_stack[-1].append(value_810)
                                                            value_811 = _Cell(value_810)
                                                            _stmt_stack[-1].append(value_811)
                                                            value_812 = local_t2p_l1027_13f322c0dc_1.get()
                                                            _stmt_stack[-1].append(value_812)
                                                            value_813 = _Cell(value_812)
                                                            _stmt_stack[-1].append(value_813)
                                                            def value_814(capture0, capture1):
                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                    return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                def clone():
                                                                    value_815 = capture0.get()
                                                                    value_816 = _Cell(value_815)
                                                                    value_817 = capture1.get()
                                                                    value_818 = _storage._copy_e18b50ad06c684(value_817, True)
                                                                    value_819 = _Cell(value_818)
                                                                    return value_814(value_816, value_819)
                                                                return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2), (state, capture0, capture1,))
                                                            value_820 = _roots.keep(value_814(value_811, value_813))
                                                            value_821 = _Cell(value_820)
                                                            _stmt_stack[-1].append(value_821)
                                                            value_822 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_805, value_806, value_807, value_808, value_809, value_821)
                                                            _stmt_stack[-1].append(value_822)
                                                            value_823 = _Cell(value_822)
                                                            _stmt_stack[-1].append(value_823)
                                                            value_824 = _roots.keep(_Vector([value_823], 1))
                                                            local_t2p_l1091_b2f5ec971b_824 = _roots.bind(_Cell(value_824))
                                                        value_826 = _roots.keep(local_t2p_l1091_b2f5ec971b_824)
                                                        value_827 = value_826
                                                    value_828 = _Cell(value_827)
                                                    _stmt_stack[-1].append(value_828)
                                                    value_829 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_800, value_802, value_804, value_828)
                                                    _stmt_stack[-1].append(value_829)
                                                    value_830 = value_829
                                        value_781()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_831 = local_t2p_l1075_ffeb29e619_621.get()
                                    _stmt_stack[-1].append(value_831)
                                    raise _Thrown("_exception_e18b50ad06c684", value_831, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_578:
                    value_577 = value_578
                if not isinstance(value_577, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_577):
                            pass
                    except BaseException as value_578:
                        value_577 = value_578
                if value_577 is not None:
                    raise value_577
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_832 = False
                            value_833 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_832,))
                            local_t2p_l1092_b1d9b8ff39_833 = value_833
                            _roots.scopes[-1].append(local_t2p_l1092_b1d9b8ff39_833)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_835 = local_t2p_l1039_1785849b0e_46.get()
                            _stmt_stack[-1].append(value_835)
                            value_836 = _Cell(value_835)
                            _stmt_stack[-1].append(value_836)
                            value_837 = local_t2p_l1092_b1d9b8ff39_833
                            value_838 = _Cell(value_837)
                            _stmt_stack[-1].append(value_838)
                            value_839 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_836, value_838)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_840 = local_t2p_l1092_b1d9b8ff39_833
                        value_841 = value_840
                    value_842 = _roots.keep(value_841)
            except (_Return, _Thrown) as _stmt_error:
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
                value_843 = local_t2p_l1042_a61ab5391d_58
                value_844 = _Cell(value_843)
                _stmt_stack[-1].append(value_844)
                value_845 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_844)
                _stmt_stack[-1].append(value_845)
                value_846 = _Cell(value_845)
                _stmt_stack[-1].append(value_846)
                value_847 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_846)
                if value_847:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_848 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_848)
                                        value_849 = _Cell(True)
                                        _stmt_stack[-1].append(value_849)
                                        value_850 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_848, value_849)
                                        _stmt_stack[-1].append(value_850)
                                        local_t2p_l1093_c475a4fb51_850 = value_850
                                        _roots.scopes[-1].append(local_t2p_l1093_c475a4fb51_850)
                                    with _roots.heap.statement_context:
                                        value_852 = local_t2p_l1093_c475a4fb51_850
                                        value_853 = _Cell(value_852)
                                        _stmt_stack[-1].append(value_853)
                                        value_854 = "resolve"
                                        value_855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_854,))
                                        _stmt_stack[-1].append(value_855)
                                        value_856 = _Cell(value_855)
                                        _stmt_stack[-1].append(value_856)
                                        value_857 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_853, value_856)
                                        _stmt_stack[-1].append(value_857)
                                        local_t2p_l1094_94c0690383_857 = value_857
                                        _roots.scopes[-1].append(local_t2p_l1094_94c0690383_857)
                                    with _roots.heap.statement_context:
                                        value_859 = local_t2p_l1093_c475a4fb51_850
                                        value_860 = _Cell(value_859)
                                        _stmt_stack[-1].append(value_860)
                                        value_861 = local_t2p_l1094_94c0690383_857
                                        value_862 = _Cell(value_861)
                                        _stmt_stack[-1].append(value_862)
                                        value_863 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_860, value_862)
                                        _stmt_stack[-1].append(value_863)
                                        local_t2p_l1095_baf5403672_863 = value_863
                                        _roots.scopes[-1].append(local_t2p_l1095_baf5403672_863)
                                    value_865 = local_t2p_l1095_baf5403672_863
                                    value_866 = _Cell(value_865)
                                    _stmt_stack[-1].append(value_866)
                                    value_867 = local_t2p_l1093_c475a4fb51_850
                                    value_868 = _Cell(value_867)
                                    _stmt_stack[-1].append(value_868)
                                    value_869 = local_t2p_l1094_94c0690383_857
                                    value_870 = _Cell(value_869)
                                    _stmt_stack[-1].append(value_870)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_871 = local_t2p_l1038_e517f62b16_42
                                            value_872 = _Cell(value_871)
                                            _stmt_stack[-1].append(value_872)
                                            value_873 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_872)
                                            _stmt_stack[-1].append(value_873)
                                            value_874 = _Cell(value_873)
                                            _stmt_stack[-1].append(value_874)
                                            value_875 = _roots.keep(_Vector([value_874], 1))
                                            local_t2p_l1096_5d05e007d6_875 = _roots.bind(_Cell(value_875))
                                        value_877 = _roots.keep(local_t2p_l1096_5d05e007d6_875)
                                        value_878 = value_877
                                    value_879 = _Cell(value_878)
                                    _stmt_stack[-1].append(value_879)
                                    value_880 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_866, value_868, value_870, value_879)
                                    _stmt_stack[-1].append(value_880)
                                    value_881 = value_880
                                local_t2p_l1097_e0f447ecb2_881 = value_881
                                _roots.scopes[-1].append(local_t2p_l1097_e0f447ecb2_881)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_883 = local_t2p_l1097_e0f447ecb2_881
                                value_884 = _Cell(value_883)
                                _stmt_stack[-1].append(value_884)
                                value_885 = "then"
                                value_886 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_885,))
                                _stmt_stack[-1].append(value_886)
                                value_887 = _Cell(value_886)
                                _stmt_stack[-1].append(value_887)
                                value_888 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_884, value_887)
                                _stmt_stack[-1].append(value_888)
                                local_t2p_l1098_5d247c8d0c_888 = value_888
                                _roots.scopes[-1].append(local_t2p_l1098_5d247c8d0c_888)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_890 = local_t2p_l1097_e0f447ecb2_881
                                value_891 = _Cell(value_890)
                                _stmt_stack[-1].append(value_891)
                                value_892 = local_t2p_l1098_5d247c8d0c_888
                                value_893 = _Cell(value_892)
                                _stmt_stack[-1].append(value_893)
                                value_894 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_891, value_893)
                                _stmt_stack[-1].append(value_894)
                                local_t2p_l1099_8ad209721c_894 = value_894
                                _roots.scopes[-1].append(local_t2p_l1099_8ad209721c_894)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_896 = local_t2p_l1099_8ad209721c_894
                            value_897 = _Cell(value_896)
                            _stmt_stack[-1].append(value_897)
                            value_898 = local_t2p_l1097_e0f447ecb2_881
                            value_899 = _Cell(value_898)
                            _stmt_stack[-1].append(value_899)
                            value_900 = local_t2p_l1098_5d247c8d0c_888
                            value_901 = _Cell(value_900)
                            _stmt_stack[-1].append(value_901)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_902 = local_t2p_l1040_4a3a623d6b_50
                                    value_903 = _Cell(value_902)
                                    _stmt_stack[-1].append(value_903)
                                    value_904 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_903)
                                    _stmt_stack[-1].append(value_904)
                                    value_905 = _Cell(value_904)
                                    _stmt_stack[-1].append(value_905)
                                    value_906 = local_t2p_l1041_ac7d1b4b58_54.get()
                                    _stmt_stack[-1].append(value_906)
                                    value_907 = _Cell(value_906)
                                    _stmt_stack[-1].append(value_907)
                                    value_908 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_907)
                                    _stmt_stack[-1].append(value_908)
                                    value_909 = _Cell(value_908)
                                    _stmt_stack[-1].append(value_909)
                                    value_910 = _roots.keep(_Vector([value_905, value_909], 2))
                                    local_t2p_l1100_f951e1fb31_910 = _roots.bind(_Cell(value_910))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_912 = _roots.keep(local_t2p_l1100_f951e1fb31_910)
                                value_913 = value_912
                            value_914 = _Cell(value_913)
                            _stmt_stack[-1].append(value_914)
                            value_915 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_897, value_899, value_901, value_914)
                            _stmt_stack[-1].append(value_915)
                            value_916 = value_915
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_917 = local_t2p_l1038_e517f62b16_42
                        value_918 = _Cell(value_917)
                        _stmt_stack[-1].append(value_918)
                        value_919 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_918)
                        _stmt_stack[-1].append(value_919)
                        local_t2p_l1101_34f40f1705_919 = value_919
                        _roots.scopes[-1].append(local_t2p_l1101_34f40f1705_919)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_921 = local_t2p_l1101_34f40f1705_919
                    value_922 = value_921.tag
                    value_923 = value_922 == 0
                    value_924 = value_923
                    if not value_923:
                        value_925 = local_t2p_l1101_34f40f1705_919
                        value_926 = value_925.tag
                        value_927 = value_926 == 1
                        value_924 = value_927
                    if value_924:
                        value_929 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_929)
                        value_928 = value_929
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_930 = local_t2p_l1101_34f40f1705_919
                                        local_t2p_l1102_f3c56e2d52_930 = value_930
                                        _roots.scopes[-1].append(local_t2p_l1102_f3c56e2d52_930)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_932 = local_t2p_l1102_f3c56e2d52_930
                                        value_933 = _Cell(value_932)
                                        _stmt_stack[-1].append(value_933)
                                        value_934 = "catch"
                                        value_935 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_934,))
                                        _stmt_stack[-1].append(value_935)
                                        value_936 = _Cell(value_935)
                                        _stmt_stack[-1].append(value_936)
                                        value_937 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_933, value_936)
                                        _stmt_stack[-1].append(value_937)
                                        local_t2p_l1103_a74c1398dc_937 = value_937
                                        _roots.scopes[-1].append(local_t2p_l1103_a74c1398dc_937)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_939 = local_t2p_l1102_f3c56e2d52_930
                                        value_940 = _Cell(value_939)
                                        _stmt_stack[-1].append(value_940)
                                        value_941 = local_t2p_l1103_a74c1398dc_937
                                        value_942 = _Cell(value_941)
                                        _stmt_stack[-1].append(value_942)
                                        value_943 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_940, value_942)
                                        _stmt_stack[-1].append(value_943)
                                        local_t2p_l1104_b2e9ccb814_943 = value_943
                                        _roots.scopes[-1].append(local_t2p_l1104_b2e9ccb814_943)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_945 = local_t2p_l1104_b2e9ccb814_943
                                    value_946 = _Cell(value_945)
                                    _stmt_stack[-1].append(value_946)
                                    value_947 = local_t2p_l1102_f3c56e2d52_930
                                    value_948 = _Cell(value_947)
                                    _stmt_stack[-1].append(value_948)
                                    value_949 = local_t2p_l1103_a74c1398dc_937
                                    value_950 = _Cell(value_949)
                                    _stmt_stack[-1].append(value_950)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_951 = _Cell("")
                                            _stmt_stack[-1].append(value_951)
                                            value_952 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_952)
                                            value_953 = _Cell("")
                                            _stmt_stack[-1].append(value_953)
                                            value_954 = _Cell(False)
                                            _stmt_stack[-1].append(value_954)
                                            value_955 = _Cell(True)
                                            _stmt_stack[-1].append(value_955)
                                            value_956 = local_t2p_l1026_e9986fd524_0.get()
                                            _stmt_stack[-1].append(value_956)
                                            value_957 = _Cell(value_956)
                                            _stmt_stack[-1].append(value_957)
                                            value_958 = local_t2p_l1035_96afe2a29e_30.get()
                                            _stmt_stack[-1].append(value_958)
                                            value_959 = _Cell(value_958)
                                            _stmt_stack[-1].append(value_959)
                                            value_960 = local_t2p_l1037_810c09e7d3_38.get()
                                            _stmt_stack[-1].append(value_960)
                                            value_961 = _Cell(value_960)
                                            _stmt_stack[-1].append(value_961)
                                            value_962 = local_t2p_l1048_766e164b27_82.get()
                                            _stmt_stack[-1].append(value_962)
                                            value_963 = _Cell(value_962)
                                            _stmt_stack[-1].append(value_963)
                                            def value_964(capture0, capture1, capture2, capture3):
                                                def invoke(argument4, argument5, argument6, argument7):
                                                    return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                                def clone():
                                                    value_965 = capture0.get()
                                                    value_966 = _Cell(value_965)
                                                    value_967 = capture1.get()
                                                    value_968 = _Cell(value_967)
                                                    value_969 = capture2.get()
                                                    value_970 = _Cell(value_969)
                                                    value_971 = capture3.get()
                                                    value_972 = _Cell(value_971)
                                                    return value_964(value_966, value_968, value_970, value_972)
                                                return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a), (state, capture0, capture1, capture2, capture3,))
                                            value_973 = _roots.keep(value_964(value_957, value_959, value_961, value_963))
                                            value_974 = _Cell(value_973)
                                            _stmt_stack[-1].append(value_974)
                                            value_975 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_951, value_952, value_953, value_954, value_955, value_974)
                                            _stmt_stack[-1].append(value_975)
                                            value_976 = _Cell(value_975)
                                            _stmt_stack[-1].append(value_976)
                                            value_977 = _roots.keep(_Vector([value_976], 1))
                                            local_t2p_l1105_9b84fb5548_977 = _roots.bind(_Cell(value_977))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_979 = _roots.keep(local_t2p_l1105_9b84fb5548_977)
                                        value_980 = value_979
                                    value_981 = _Cell(value_980)
                                    _stmt_stack[-1].append(value_981)
                                    value_982 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_946, value_948, value_950, value_981)
                                    _stmt_stack[-1].append(value_982)
                                    value_983 = value_982
                                local_t2p_l1106_9c8d00aa3c_983 = value_983
                                _roots.scopes[-1].append(local_t2p_l1106_9c8d00aa3c_983)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_985 = local_t2p_l1106_9c8d00aa3c_983
                                value_986 = _Cell(value_985)
                                _stmt_stack[-1].append(value_986)
                                value_987 = "catch"
                                value_988 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_987,))
                                _stmt_stack[-1].append(value_988)
                                value_989 = _Cell(value_988)
                                _stmt_stack[-1].append(value_989)
                                value_990 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_986, value_989)
                                _stmt_stack[-1].append(value_990)
                                local_t2p_l1107_9cec19b6df_990 = value_990
                                _roots.scopes[-1].append(local_t2p_l1107_9cec19b6df_990)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_992 = local_t2p_l1106_9c8d00aa3c_983
                                value_993 = _Cell(value_992)
                                _stmt_stack[-1].append(value_993)
                                value_994 = local_t2p_l1107_9cec19b6df_990
                                value_995 = _Cell(value_994)
                                _stmt_stack[-1].append(value_995)
                                value_996 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_993, value_995)
                                _stmt_stack[-1].append(value_996)
                                local_t2p_l1108_afe448de57_996 = value_996
                                _roots.scopes[-1].append(local_t2p_l1108_afe448de57_996)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_998 = local_t2p_l1108_afe448de57_996
                            value_999 = _Cell(value_998)
                            _stmt_stack[-1].append(value_999)
                            value_1000 = local_t2p_l1106_9c8d00aa3c_983
                            value_1001 = _Cell(value_1000)
                            _stmt_stack[-1].append(value_1001)
                            value_1002 = local_t2p_l1107_9cec19b6df_990
                            value_1003 = _Cell(value_1002)
                            _stmt_stack[-1].append(value_1003)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1004 = _Cell("")
                                    _stmt_stack[-1].append(value_1004)
                                    value_1005 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_1005)
                                    value_1006 = _Cell("")
                                    _stmt_stack[-1].append(value_1006)
                                    value_1007 = _Cell(False)
                                    _stmt_stack[-1].append(value_1007)
                                    value_1008 = _Cell(True)
                                    _stmt_stack[-1].append(value_1008)
                                    value_1009 = local_t2p_l1026_e9986fd524_0.get()
                                    _stmt_stack[-1].append(value_1009)
                                    value_1010 = _Cell(value_1009)
                                    _stmt_stack[-1].append(value_1010)
                                    value_1011 = local_t2p_l1027_13f322c0dc_1.get()
                                    _stmt_stack[-1].append(value_1011)
                                    value_1012 = _Cell(value_1011)
                                    _stmt_stack[-1].append(value_1012)
                                    def value_1013(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1014 = capture0.get()
                                            value_1015 = _Cell(value_1014)
                                            value_1016 = capture1.get()
                                            value_1017 = _storage._copy_e18b50ad06c684(value_1016, True)
                                            value_1018 = _Cell(value_1017)
                                            return value_1013(value_1015, value_1018)
                                        return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4), (state, capture0, capture1,))
                                    value_1019 = _roots.keep(value_1013(value_1010, value_1012))
                                    value_1020 = _Cell(value_1019)
                                    _stmt_stack[-1].append(value_1020)
                                    value_1021 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1004, value_1005, value_1006, value_1007, value_1008, value_1020)
                                    _stmt_stack[-1].append(value_1021)
                                    value_1022 = _Cell(value_1021)
                                    _stmt_stack[-1].append(value_1022)
                                    value_1023 = _roots.keep(_Vector([value_1022], 1))
                                    local_t2p_l1109_d7d3661532_1023 = _roots.bind(_Cell(value_1023))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1025 = _roots.keep(local_t2p_l1109_d7d3661532_1023)
                                value_1026 = value_1025
                            value_1027 = _Cell(value_1026)
                            _stmt_stack[-1].append(value_1027)
                            value_1028 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_999, value_1001, value_1003, value_1027)
                            _stmt_stack[-1].append(value_1028)
                            value_1029 = value_1028
                        value_928 = value_1029
                    value_1030 = _roots.keep(value_928)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1031 = local_t2p_l1050_c6e972a369_90
                value_1032 = _Cell(value_1031)
                _stmt_stack[-1].append(value_1032)
                value_1033 = _Cell("disposeAsync")
                _stmt_stack[-1].append(value_1033)
                value_1034 = _Cell(0.0)
                _stmt_stack[-1].append(value_1034)
                value_1035 = _Cell("")
                _stmt_stack[-1].append(value_1035)
                value_1036 = _Cell(False)
                _stmt_stack[-1].append(value_1036)
                value_1037 = _Cell(True)
                _stmt_stack[-1].append(value_1037)
                value_1038 = local_t2p_l1026_e9986fd524_0.get()
                _stmt_stack[-1].append(value_1038)
                value_1039 = _Cell(value_1038)
                _stmt_stack[-1].append(value_1039)
                value_1040 = local_t2p_l1035_96afe2a29e_30.get()
                _stmt_stack[-1].append(value_1040)
                value_1041 = _Cell(value_1040)
                _stmt_stack[-1].append(value_1041)
                value_1042 = local_t2p_l1037_810c09e7d3_38.get()
                _stmt_stack[-1].append(value_1042)
                value_1043 = _Cell(value_1042)
                _stmt_stack[-1].append(value_1043)
                value_1044 = local_t2p_l1048_766e164b27_82.get()
                _stmt_stack[-1].append(value_1044)
                value_1045 = _Cell(value_1044)
                _stmt_stack[-1].append(value_1045)
                def value_1046(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_1047 = capture0.get()
                        value_1048 = _Cell(value_1047)
                        value_1049 = capture1.get()
                        value_1050 = _Cell(value_1049)
                        value_1051 = capture2.get()
                        value_1052 = _Cell(value_1051)
                        value_1053 = capture3.get()
                        value_1054 = _Cell(value_1053)
                        return value_1046(value_1048, value_1050, value_1052, value_1054)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062), (state, capture0, capture1, capture2, capture3,))
                value_1055 = _roots.keep(value_1046(value_1039, value_1041, value_1043, value_1045))
                value_1056 = _Cell(value_1055)
                _stmt_stack[-1].append(value_1056)
                value_1057 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1033, value_1034, value_1035, value_1036, value_1037, value_1056)
                _stmt_stack[-1].append(value_1057)
                value_1058 = _Cell(value_1057)
                _stmt_stack[-1].append(value_1058)
                value_1059 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1032, value_1058)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1060 = local_t2p_l1049_1a0bc7ea77_86
                        value_1061 = _Cell(value_1060)
                        _stmt_stack[-1].append(value_1061)
                        value_1062 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1061)
                        _stmt_stack[-1].append(value_1062)
                        local_t2p_l1110_fb1984120f_1062 = value_1062
                        _roots.scopes[-1].append(local_t2p_l1110_fb1984120f_1062)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1064 = "then"
                        value_1065 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1064,))
                        local_t2p_l1111_d7942d751b_1065 = value_1065
                        _roots.scopes[-1].append(local_t2p_l1111_d7942d751b_1065)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1067 = _Cell("")
                            _stmt_stack[-1].append(value_1067)
                            value_1068 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1068)
                            value_1069 = local_t2p_l1038_e517f62b16_42
                            value_1070 = _Cell(value_1069)
                            _stmt_stack[-1].append(value_1070)
                            value_1071 = local_t2p_l1050_c6e972a369_90
                            value_1072 = _Cell(value_1071)
                            _stmt_stack[-1].append(value_1072)
                            value_1073 = local_t2p_l1026_e9986fd524_0.get()
                            _stmt_stack[-1].append(value_1073)
                            value_1074 = _Cell(value_1073)
                            _stmt_stack[-1].append(value_1074)
                            def value_1075(capture0, capture1, capture2):
                                def invoke(argument3, argument4):
                                    return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_1076 = capture0.get()
                                    value_1077 = _Cell(value_1076)
                                    value_1078 = capture1.get()
                                    value_1079 = _Cell(value_1078)
                                    value_1080 = capture2.get()
                                    value_1081 = _Cell(value_1080)
                                    return value_1075(value_1077, value_1079, value_1081)
                                return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249), (state, capture0, capture1, capture2,))
                            value_1082 = _roots.keep(value_1075(value_1070, value_1072, value_1074))
                            value_1083 = _Cell(value_1082)
                            _stmt_stack[-1].append(value_1083)
                            value_1084 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_1067, value_1068, value_1083)
                            _stmt_stack[-1].append(value_1084)
                            local_t2p_l1112_37cf3d75dc_1084 = value_1084
                            _roots.scopes[-1].append(local_t2p_l1112_37cf3d75dc_1084)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1086 = local_t2p_l1110_fb1984120f_1062
                            value_1087 = _Cell(value_1086)
                            _stmt_stack[-1].append(value_1087)
                            value_1088 = local_t2p_l1111_d7942d751b_1065
                            value_1089 = _Cell(value_1088)
                            _stmt_stack[-1].append(value_1089)
                            value_1090 = local_t2p_l1112_37cf3d75dc_1084
                            value_1091 = _Cell(value_1090)
                            _stmt_stack[-1].append(value_1091)
                            value_1092 = _Cell(True)
                            _stmt_stack[-1].append(value_1092)
                            value_1093 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1087, value_1089, value_1091, value_1092)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1094 = local_t2p_l1112_37cf3d75dc_1084
                        value_1095 = value_1094
                    value_1096 = _roots.keep(value_1095)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1097 = local_t2p_l1049_1a0bc7ea77_86
                value_1098 = _Cell(value_1097)
                _stmt_stack[-1].append(value_1098)
                value_1099 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1098)
                _stmt_stack[-1].append(value_1099)
                raise _Return(value_1099)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1100)
                raise _Return(value_1100)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678(state, local_t2p_l1126_0bb08889cf_0, local_t2p_l1127_4f25995696_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678, unit_4d89f1d7a209, unit_60fbd6d9aa40, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678 = True
    with state._heap.frame(state, (local_t2p_l1126_0bb08889cf_0, local_t2p_l1127_4f25995696_1,)) as _roots:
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
                                with _roots.heap.scope_context:
                                    try:
                                        value_3 = _Vector([], 0)
                                        local_t2p_l1128_a1f5f07b7e_3 = _roots.bind(_Cell(value_3))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_5 = _roots.keep(local_t2p_l1128_a1f5f07b7e_3)
                                        value_6 = _Cell(value_5)
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = local_t2p_l1127_4f25995696_1.get()
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell(value_7)
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = _Cell("_disposables")
                                        _stmt_stack[-1].append(value_9)
                                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                                        _stmt_stack[-1].append(value_10)
                                        value_11 = _Cell(value_10)
                                        _stmt_stack[-1].append(value_11)
                                        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_6, value_11)
                                    value_13 = _roots.keep(local_t2p_l1128_a1f5f07b7e_3)
                                    value_14 = value_13
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l1129_24b8944fa4_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l1129_24b8944fa4_16)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_18 = local_t2p_l1129_24b8944fa4_16
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = "map"
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l1130_1245eab668_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l1130_1245eab668_23)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_25 = local_t2p_l1129_24b8944fa4_16
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l1130_1245eab668_23
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l1131_ecf8788dfa_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l1131_ecf8788dfa_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = local_t2p_l1131_ecf8788dfa_29
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1129_24b8944fa4_16
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l1130_1245eab668_23
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_37 = _Cell("")
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(False)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(True)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l1126_0bb08889cf_0.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    def value_44(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_45 = capture0.get()
                                            value_46 = _Cell(value_45)
                                            return value_44(value_46)
                                        return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c), (state, capture0,))
                                    value_47 = _roots.keep(value_44(value_43))
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_37, value_38, value_39, value_40, value_41, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _roots.keep(_Vector([value_50], 1))
                                    local_t2p_l1132_4570ac54ee_51 = _roots.bind(_Cell(value_51))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_53 = _roots.keep(local_t2p_l1132_4570ac54ee_51)
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = value_56
                        local_t2p_l1133_0ef4a9882e_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l1133_0ef4a9882e_57)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_59 = local_t2p_l1133_0ef4a9882e_57
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = "filter"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l1134_0760a10d62_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l1134_0760a10d62_64)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_66 = local_t2p_l1133_0ef4a9882e_57
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l1134_0760a10d62_64
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l1135_2adecf0759_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l1135_2adecf0759_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = local_t2p_l1135_2adecf0759_70
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l1133_0ef4a9882e_57
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1134_0760a10d62_64
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_78 = _Cell("Boolean")
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(True)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_78, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _roots.keep(_Vector([value_81], 1))
                            local_t2p_l1136_47c7ec5d96_82 = _roots.bind(_Cell(value_82))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_84 = _roots.keep(local_t2p_l1136_47c7ec5d96_82)
                        value_85 = value_84
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
                _roots.operands[0].append(value_88)
                return value_88
            except (_Return, _Thrown) as _stmt_error:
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
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_89)
                return value_89
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd(state, local_t2p_l1236_b2972e2f1a_0, local_t2p_l1237_51684aa8a9_1, local_t2p_l1238_cfe46f1cdd_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd = True
    with state._heap.frame(state, (local_t2p_l1236_b2972e2f1a_0, local_t2p_l1237_51684aa8a9_1, local_t2p_l1238_cfe46f1cdd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1236_b2972e2f1a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1237_51684aa8a9_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614(state, local_t2p_l1301_92099740ff_0, local_t2p_l1302_fa0bc6be84_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614 = True
    with state._heap.frame(state, (local_t2p_l1301_92099740ff_0, local_t2p_l1302_fa0bc6be84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1302_fa0bc6be84_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ctx")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("fiber")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("_effectiveConfig")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27(state, local_t2p_l1647_caa9f391ae_0, local_t2p_l1648_8c5590b543_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27 = True
    with state._heap.frame(state, (local_t2p_l1647_caa9f391ae_0, local_t2p_l1648_8c5590b543_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1648_8c5590b543_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1648_8c5590b543_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1647_caa9f391ae_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89(state, local_t2p_l1751_5e65aafe8c_0, local_t2p_l1752_a379a55461_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89, unit_4d00454b338b, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89 = True
    with state._heap.frame(state, (local_t2p_l1751_5e65aafe8c_0, local_t2p_l1752_a379a55461_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1752_a379a55461_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1752_a379a55461_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("inertia")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l1752_a379a55461_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1751_5e65aafe8c_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc(state, local_t2p_l1780_ea4bdc3f08_0, local_t2p_l1781_1b4cc8ff69_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc, unit_4d89f1d7a209, unit_5bbac5f8a3a6, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc = True
    with state._heap.frame(state, (local_t2p_l1780_ea4bdc3f08_0, local_t2p_l1781_1b4cc8ff69_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1781_1b4cc8ff69_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("fiber_28889")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l1782_c3dc9bbc4e_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1782_c3dc9bbc4e_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = "_revision"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        local_t2p_l1783_c846255eaf_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1783_c846255eaf_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1782_c3dc9bbc4e_6
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1783_c846255eaf_9
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_12, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1784_efa9f9f464_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1784_efa9f9f464_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l1784_efa9f9f464_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(1.0)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1785_f7aec42a27_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1785_f7aec42a27_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l1782_c3dc9bbc4e_6
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1783_c846255eaf_9
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l1785_f7aec42a27_22
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(True)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_25, value_27, value_29, value_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l1784_efa9f9f464_17
                    value_33 = value_32
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l1781_1b4cc8ff69_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1780_ea4bdc3f08_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0):
                    def invoke(argument1):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d(state, capture0, _Cell(argument1))
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _Cell(value_39)
                        return value_38(value_40)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d), (state, capture0,))
                value_41 = _roots.keep(value_38(value_37))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_42)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35(state, local_t2p_l2009_f670b30780_0, local_t2p_l2010_212b194a15_1, local_t2p_l2011_a12269e2a2_2, local_t2p_l2012_bae27620fb_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35, unit_978244ecfe9e, unit_a28d0c353178, unit_ce1b27041777, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35 = True
    with state._heap.frame(state, (local_t2p_l2009_f670b30780_0, local_t2p_l2010_212b194a15_1, local_t2p_l2011_a12269e2a2_2, local_t2p_l2012_bae27620fb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2012_bae27620fb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l2012_bae27620fb_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l2009_f670b30780_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2010_212b194a15_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l2011_a12269e2a2_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                                value_21 = _Cell(value_20)
                                value_22 = capture1.get()
                                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                                value_24 = _Cell(value_23)
                                value_25 = capture2.get()
                                value_26 = _Cell(value_25)
                                return value_18(value_21, value_24, value_26)
                            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386), (state, capture0, capture1, capture2,))
                        value_27 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l2012_bae27620fb_3.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l2009_f670b30780_0.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l2010_212b194a15_1.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l2011_a12269e2a2_2.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        def value_38(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_39 = capture0.get()
                                value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                                value_41 = _Cell(value_40)
                                value_42 = capture1.get()
                                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                                value_44 = _Cell(value_43)
                                value_45 = capture2.get()
                                value_46 = _Cell(value_45)
                                return value_38(value_41, value_44, value_46)
                            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4), (state, capture0, capture1, capture2,))
                        value_47 = _roots.keep(value_38(value_33, value_35, value_37))
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_48)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961(state, local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1, local_t2p_l2072_1a51a01082_2, local_t2p_l2073_d9ae32f1cd_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961 = True
    with state._heap.frame(state, (local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1, local_t2p_l2072_1a51a01082_2, local_t2p_l2073_d9ae32f1cd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2073_d9ae32f1cd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2070_dfad6d69bb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2071_b6da5a1728_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2072_1a51a01082_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture2.get()
                        value_21 = _Cell(value_20)
                        return value_13(value_16, value_19, value_21)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78), (state, capture0, capture1, capture2,))
                value_22 = _roots.keep(value_13(value_8, value_10, value_12))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_23)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
