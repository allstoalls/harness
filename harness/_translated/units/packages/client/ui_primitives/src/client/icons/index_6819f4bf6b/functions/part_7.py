# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_730ae70bc5 = False
def fn_packages_client_ui_primitives_src_client_730ae70bc5(state, local_t2p_l32149_dc6c9791bf_0, local_t2p_l32150_1a4078fab6_1, local_t2p_l32151_f371e2cd6d_2, local_t2p_l32152_75482e8c4c_3, local_t2p_l32153_c1985c7bc8_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_730ae70bc5"
    global _linked_fn_packages_client_ui_primitives_src_client_730ae70bc5, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5c580ef3b36b, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f6c41888e28d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_730ae70bc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import artwork_e34c5b91e6 as unit_5c580ef3b36b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_730ae70bc5 = True
    with state._heap.frame(state, (local_t2p_l32149_dc6c9791bf_0, local_t2p_l32150_1a4078fab6_1, local_t2p_l32151_f371e2cd6d_2, local_t2p_l32152_75482e8c4c_3, local_t2p_l32153_c1985c7bc8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("defaultSize")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l32154_9695ed76d7_8 = value_8
                _roots.scopes[-1].append(local_t2p_l32154_9695ed76d7_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("width")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l32155_8d58a7fdff_12 = value_12
                _roots.scopes[-1].append(local_t2p_l32155_8d58a7fdff_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("height")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l32156_2cd7269cbb_16 = value_16
                _roots.scopes[-1].append(local_t2p_l32156_2cd7269cbb_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("id")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l32157_cf5b9a9a13_20 = value_20
                _roots.scopes[-1].append(local_t2p_l32157_cf5b9a9a13_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("ICON_ARTWORK")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("ICON_ARTWORK")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l32152_75482e8c4c_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_27, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l32158_7e110bbc1b_33 = value_33
                _roots.scopes[-1].append(local_t2p_l32158_7e110bbc1b_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l32154_9695ed76d7_8
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l32158_7e110bbc1b_33
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("size")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = local_t2p_l32158_7e110bbc1b_33
                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("aspect")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l32159_8ef1cae676_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l32159_8ef1cae676_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l32159_8ef1cae676_48
                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_52)
                    value_53 = _storage._equal_722c8d56560652(value_51, value_52)
                    if value_53:
                        with _roots.heap.scope_context:
                            try:
                                value_55 = 1.0
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
                                value_57 = _Cell(value_56)
                                value_58 = 1.0
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
                                value_60 = _Cell(value_59)
                                value_61 = _Vector([value_57, value_60], 2)
                                local_t2p_l32160_32cd840caf_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l32160_32cd840caf_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_54 = value_66
                    else:
                        value_67 = local_t2p_l32159_8ef1cae676_48
                        value_68 = _storage._copy_722c8d56560652(value_67, False)
                        _stmt_stack[-1].append(value_68)
                        value_54 = value_68
                    value_69 = _roots.keep(value_54)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_70)
                _stmt_stack[-1].append(value_71)
                local_t2p_l32161_230817ac29_71 = _roots.bind(_Cell(value_71))
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l32155_8d58a7fdff_12
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32162_cd290325ac_74 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_76 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l32161_230817ac29_71.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _storage._copy_722c8d56560652(value_78, False)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    local_t2p_l32162_cd290325ac_74.value = _storage._store_722c8d56560652(local_t2p_l32162_cd290325ac_74.value, value_82)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_77:
                                if value_77.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32163_104092d540_82 = _roots.bind(_Cell(value_77.value))
                                        with _roots.heap.statement_context:
                                            value_84 = None
                                            try:
                                                try:
                                                    def value_86():
                                                        with _roots.heap.statement_context:
                                                            value_87 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_89 = local_t2p_l32161_230817ac29_71.get()
                                                                        _stmt_stack[-1].append(value_89)
                                                                        value_90 = _storage._copy_722c8d56560652(value_89, False)
                                                                        _stmt_stack[-1].append(value_90)
                                                                        value_91 = _Cell(value_90)
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_91)
                                                                except _Thrown as value_88:
                                                                    if value_88.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32164_dd2f6cb3f0_92 = _roots.bind(_Cell(value_88.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_88:
                                                                value_87 = value_88
                                                            if not isinstance(value_87, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_87):
                                                                        pass
                                                                except BaseException as value_88:
                                                                    value_87 = value_88
                                                            if value_87 is not None:
                                                                raise value_87
                                                    value_86()
                                                except _Thrown as value_85:
                                                    if value_85.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32165_c6c22d1266_93 = _roots.bind(_Cell(value_85.value))
                                                    else:
                                                        raise
                                            except BaseException as value_85:
                                                value_84 = value_85
                                            if not isinstance(value_84, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_84):
                                                        pass
                                                except BaseException as value_85:
                                                    value_84 = value_85
                                            if value_84 is not None:
                                                raise value_84
                                        _stmt_stack.append([])
                                        try:
                                            value_95 = local_t2p_l32163_104092d540_82.get()
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _storage._copy_722c8d56560652(value_95, False)
                                            _stmt_stack[-1].append(value_96)
                                            raise _Thrown("_exception_722c8d56560652", value_96, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_77:
                            value_76 = value_77
                        if not isinstance(value_76, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_76):
                                    pass
                            except BaseException as value_77:
                                value_76 = value_77
                        if value_76 is not None:
                            raise value_76
                    value_97 = local_t2p_l32162_cd290325ac_74.get()
                    _stmt_stack[-1].append(value_97)
                    value_98 = _storage._copy_722c8d56560652(value_97, False)
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_100)
            with _roots.heap.statement_context:
                value_102 = local_t2p_l32156_2cd7269cbb_16
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32166_e5a90f6ceb_103 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_105 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_107 = local_t2p_l32161_230817ac29_71.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _storage._copy_722c8d56560652(value_107, False)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_109, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    local_t2p_l32166_e5a90f6ceb_103.value = _storage._store_722c8d56560652(local_t2p_l32166_e5a90f6ceb_103.value, value_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_106:
                                if value_106.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32167_37aa6fbfee_111 = _roots.bind(_Cell(value_106.value))
                                        with _roots.heap.statement_context:
                                            value_113 = None
                                            try:
                                                try:
                                                    def value_115():
                                                        with _roots.heap.statement_context:
                                                            value_116 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_118 = local_t2p_l32161_230817ac29_71.get()
                                                                        _stmt_stack[-1].append(value_118)
                                                                        value_119 = _storage._copy_722c8d56560652(value_118, False)
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = _Cell(value_119)
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_120)
                                                                except _Thrown as value_117:
                                                                    if value_117.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32168_a4405e96c6_121 = _roots.bind(_Cell(value_117.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_117:
                                                                value_116 = value_117
                                                            if not isinstance(value_116, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_116):
                                                                        pass
                                                                except BaseException as value_117:
                                                                    value_116 = value_117
                                                            if value_116 is not None:
                                                                raise value_116
                                                    value_115()
                                                except _Thrown as value_114:
                                                    if value_114.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32169_1998cb21e5_122 = _roots.bind(_Cell(value_114.value))
                                                    else:
                                                        raise
                                            except BaseException as value_114:
                                                value_113 = value_114
                                            if not isinstance(value_113, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_113):
                                                        pass
                                                except BaseException as value_114:
                                                    value_113 = value_114
                                            if value_113 is not None:
                                                raise value_113
                                        _stmt_stack.append([])
                                        try:
                                            value_124 = local_t2p_l32167_37aa6fbfee_111.get()
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _storage._copy_722c8d56560652(value_124, False)
                                            _stmt_stack[-1].append(value_125)
                                            raise _Thrown("_exception_722c8d56560652", value_125, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_106:
                            value_105 = value_106
                        if not isinstance(value_105, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_105):
                                    pass
                            except BaseException as value_106:
                                value_105 = value_106
                        if value_105 is not None:
                            raise value_105
                    value_126 = local_t2p_l32166_e5a90f6ceb_103.get()
                    _stmt_stack[-1].append(value_126)
                    value_127 = _storage._copy_722c8d56560652(value_126, False)
                    _stmt_stack[-1].append(value_127)
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_103, value_129)
            _stmt_stack.append([])
            try:
                value_131 = local_t2p_l32161_230817ac29_71.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _storage._copy_722c8d56560652(value_131, False)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(2.0)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_133, value_134)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_136 = local_t2p_l32157_cf5b9a9a13_20
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell("iconSymbolId")
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("iconSymbolId")
                _stmt_stack[-1].append(value_141)
                value_142 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_139, value_140, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                with _roots.heap.scope_context:
                    try:
                        value_146 = local_t2p_l32152_75482e8c4c_3.get()
                        value_147 = _storage._copy_722c8d56560652(value_146, False)
                        value_148 = _Cell(value_147)
                        value_149 = local_t2p_l32153_c1985c7bc8_4.get()
                        value_150 = _storage._copy_722c8d56560652(value_149, False)
                        value_151 = _Cell(value_150)
                        value_152 = _Vector([value_148, value_151], 2)
                        local_t2p_l32170_1a7d0dbabb_152 = _roots.bind(_Cell(value_152))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_154 = _roots.keep(local_t2p_l32170_1a7d0dbabb_152)
                    value_155 = value_154
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("iconSymbolId")
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(True)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_143, value_145, value_156, value_157, value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_137, value_160)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_162 = _Cell("")
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(1.0)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell("")
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(False)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(True)
                _stmt_stack[-1].append(value_166)
                value_167 = local_t2p_l32154_9695ed76d7_8
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = local_t2p_l32155_8d58a7fdff_12
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = local_t2p_l32156_2cd7269cbb_16
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = local_t2p_l32157_cf5b9a9a13_20
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                def value_175(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_17cf11510d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_176 = capture0.get()
                        value_177 = _Cell(value_176)
                        value_178 = capture1.get()
                        value_179 = _Cell(value_178)
                        value_180 = capture2.get()
                        value_181 = _Cell(value_180)
                        value_182 = capture3.get()
                        value_183 = _Cell(value_182)
                        return value_175(value_177, value_179, value_181, value_183)
                    return _Function(unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_17cf11510d, invoke, clone, state._function_code(unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_17cf11510d), (state, capture0, capture1, capture2, capture3,))
                value_184 = _roots.keep(value_175(value_168, value_170, value_172, value_174))
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_162, value_163, value_164, value_165, value_166, value_185)
                _stmt_stack[-1].append(value_186)
                raise _Return(value_186)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_187)
                raise _Return(value_187)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_ui_primitives_src_client_51d6aad163 = False
def fn_packages_client_ui_primitives_src_client_51d6aad163(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_51d6aad163"
    global _linked_fn_packages_client_ui_primitives_src_client_51d6aad163, unit_54c15ed27d95, unit_5c580ef3b36b
    if not _linked_fn_packages_client_ui_primitives_src_client_51d6aad163:
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import artwork_e34c5b91e6 as unit_5c580ef3b36b
        _linked_fn_packages_client_ui_primitives_src_client_51d6aad163 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
                value_6 = _Cell(value_5)
                value_7 = _Vector([value_2, value_4, value_6], 3)
                local_t2p_l32425_8ccc216d35_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l32425_8ccc216d35_7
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

_linked_fn_packages_client_ui_primitives_src_client_0f2db71e14 = False
def fn_packages_client_ui_primitives_src_client_0f2db71e14(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0f2db71e14"
    global _linked_fn_packages_client_ui_primitives_src_client_0f2db71e14, unit_5f1acd6a945c, unit_abb615b92f9a, unit_ee4fbccb8fe4
    if not _linked_fn_packages_client_ui_primitives_src_client_0f2db71e14:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_3 as unit_abb615b92f9a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_d as unit_ee4fbccb8fe4
        _linked_fn_packages_client_ui_primitives_src_client_0f2db71e14 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("jsx")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("react/jsx-runtime")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_ee4fbccb8fe4.fn_packages_client_ui_primitives_src_client_0c30c14890(state)
                    def clone():
                        return value_3()
                    return _Function(unit_ee4fbccb8fe4.fn_packages_client_ui_primitives_src_client_0c30c14890, invoke, clone, state._function_code(unit_ee4fbccb8fe4.fn_packages_client_ui_primitives_src_client_0c30c14890), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("ICON_ARTWORK")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./artwork.ts")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_6915faecaa(state)
                    def clone():
                        return value_10()
                    return _Function(unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_6915faecaa, invoke, clone, state._function_code(unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_6915faecaa), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("iconSymbolId")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./artwork.ts")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_6915faecaa(state)
                    def clone():
                        return value_17()
                    return _Function(unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_6915faecaa, invoke, clone, state._function_code(unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_6915faecaa), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _roots.keep(_Vector([value_7, value_14, value_21], 3))
                local_t2p_l32427_946c696bc1_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l32427_946c696bc1_22
                _roots.operands[0].append(value_24)
                return value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_2244bbaa25 = False
def fn_packages_client_ui_primitives_src_client_2244bbaa25(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2244bbaa25"
    global _linked_fn_packages_client_ui_primitives_src_client_2244bbaa25, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_2244bbaa25:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_2244bbaa25 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_bcf566889b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_35c2034f60 = False
def fn_packages_client_ui_primitives_src_client_35c2034f60(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_35c2034f60"
    global _linked_fn_packages_client_ui_primitives_src_client_35c2034f60, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_35c2034f60:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_35c2034f60 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_da1b49f413.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_7d6d17b1d1 = False
def fn_packages_client_ui_primitives_src_client_7d6d17b1d1(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7d6d17b1d1"
    global _linked_fn_packages_client_ui_primitives_src_client_7d6d17b1d1, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_7d6d17b1d1:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_7d6d17b1d1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_5dd65d4b16.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_4b492b807c = False
def fn_packages_client_ui_primitives_src_client_4b492b807c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4b492b807c"
    global _linked_fn_packages_client_ui_primitives_src_client_4b492b807c, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_4b492b807c:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_4b492b807c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_b09ac38a1a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_4671b8af54 = False
def fn_packages_client_ui_primitives_src_client_4671b8af54(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4671b8af54"
    global _linked_fn_packages_client_ui_primitives_src_client_4671b8af54, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_4671b8af54:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_4671b8af54 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_b344efb7e5.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_1f6ae8dbf0 = False
def fn_packages_client_ui_primitives_src_client_1f6ae8dbf0(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1f6ae8dbf0"
    global _linked_fn_packages_client_ui_primitives_src_client_1f6ae8dbf0, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_1f6ae8dbf0:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_1f6ae8dbf0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_6a98c6cd5a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_48a0f3a9db = False
def fn_packages_client_ui_primitives_src_client_48a0f3a9db(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_48a0f3a9db"
    global _linked_fn_packages_client_ui_primitives_src_client_48a0f3a9db, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_48a0f3a9db:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_48a0f3a9db = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_f36ab15697.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_0e7c0849b9 = False
def fn_packages_client_ui_primitives_src_client_0e7c0849b9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0e7c0849b9"
    global _linked_fn_packages_client_ui_primitives_src_client_0e7c0849b9, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_0e7c0849b9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_0e7c0849b9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_b3a1b67063.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_d79d2090a1 = False
def fn_packages_client_ui_primitives_src_client_d79d2090a1(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d79d2090a1"
    global _linked_fn_packages_client_ui_primitives_src_client_d79d2090a1, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_d79d2090a1:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_d79d2090a1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_e1a7e79aac.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_1a48e9ef4f = False
def fn_packages_client_ui_primitives_src_client_1a48e9ef4f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1a48e9ef4f"
    global _linked_fn_packages_client_ui_primitives_src_client_1a48e9ef4f, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1a48e9ef4f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1a48e9ef4f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconLayersOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_8a90288137 = False
def fn_packages_client_ui_primitives_src_client_8a90288137(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8a90288137"
    global _linked_fn_packages_client_ui_primitives_src_client_8a90288137, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8a90288137:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8a90288137 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconSettingsOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_690f2e4a7b = False
def fn_packages_client_ui_primitives_src_client_690f2e4a7b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_690f2e4a7b"
    global _linked_fn_packages_client_ui_primitives_src_client_690f2e4a7b, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_690f2e4a7b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_690f2e4a7b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconMailUnreadOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_b1a2cb8c4f = False
def fn_packages_client_ui_primitives_src_client_b1a2cb8c4f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b1a2cb8c4f"
    global _linked_fn_packages_client_ui_primitives_src_client_b1a2cb8c4f, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_b1a2cb8c4f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_b1a2cb8c4f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconRightUpOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_45e8dc502d = False
def fn_packages_client_ui_primitives_src_client_45e8dc502d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_45e8dc502d"
    global _linked_fn_packages_client_ui_primitives_src_client_45e8dc502d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_45e8dc502d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_45e8dc502d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconUploadOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_b04f6cc6ee = False
def fn_packages_client_ui_primitives_src_client_b04f6cc6ee(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b04f6cc6ee"
    global _linked_fn_packages_client_ui_primitives_src_client_b04f6cc6ee, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_b04f6cc6ee:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_b04f6cc6ee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconFilesDiffOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_c88e7fb126 = False
def fn_packages_client_ui_primitives_src_client_c88e7fb126(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c88e7fb126"
    global _linked_fn_packages_client_ui_primitives_src_client_c88e7fb126, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_c88e7fb126:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_c88e7fb126 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconInspectOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_86a0ee851a = False
def fn_packages_client_ui_primitives_src_client_86a0ee851a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_86a0ee851a"
    global _linked_fn_packages_client_ui_primitives_src_client_86a0ee851a, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_86a0ee851a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_86a0ee851a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconArchiveOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_58d4940f9b = False
def fn_packages_client_ui_primitives_src_client_58d4940f9b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_58d4940f9b"
    global _linked_fn_packages_client_ui_primitives_src_client_58d4940f9b, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_58d4940f9b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_58d4940f9b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconNowrapFillMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_048f09a424 = False
def fn_packages_client_ui_primitives_src_client_048f09a424(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_048f09a424"
    global _linked_fn_packages_client_ui_primitives_src_client_048f09a424, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_048f09a424:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_048f09a424 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconPlanOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_1c0b345fff = False
def fn_packages_client_ui_primitives_src_client_1c0b345fff(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1c0b345fff"
    global _linked_fn_packages_client_ui_primitives_src_client_1c0b345fff, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1c0b345fff:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1c0b345fff = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconFlatListOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_58cc4f67ee = False
def fn_packages_client_ui_primitives_src_client_58cc4f67ee(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_58cc4f67ee"
    global _linked_fn_packages_client_ui_primitives_src_client_58cc4f67ee, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_58cc4f67ee:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_58cc4f67ee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconWorkspaceTreeOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_397a115550 = False
def fn_packages_client_ui_primitives_src_client_397a115550(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_397a115550"
    global _linked_fn_packages_client_ui_primitives_src_client_397a115550, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_397a115550:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_397a115550 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_997c4a9496(state)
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

_linked_fn_packages_client_ui_primitives_src_client_36b5adee34 = False
def fn_packages_client_ui_primitives_src_client_36b5adee34(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_36b5adee34"
    global _linked_fn_packages_client_ui_primitives_src_client_36b5adee34, unit_abb615b92f9a
    if not _linked_fn_packages_client_ui_primitives_src_client_36b5adee34:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_3 as unit_abb615b92f9a
        _linked_fn_packages_client_ui_primitives_src_client_36b5adee34 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_8cb49d9d25(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_a45054ce3e = False
def fn_packages_client_ui_primitives_src_client_a45054ce3e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a45054ce3e"
    global _linked_fn_packages_client_ui_primitives_src_client_a45054ce3e, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_a45054ce3e:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_a45054ce3e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_04a69d0b26(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_aab095a6de = False
def fn_packages_client_ui_primitives_src_client_aab095a6de(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_aab095a6de"
    global _linked_fn_packages_client_ui_primitives_src_client_aab095a6de, unit_f6c41888e28d
    if not _linked_fn_packages_client_ui_primitives_src_client_aab095a6de:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        _linked_fn_packages_client_ui_primitives_src_client_aab095a6de = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_998c0aceb4(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_1dd108a381 = False
def fn_packages_client_ui_primitives_src_client_1dd108a381(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1dd108a381"
    global _linked_fn_packages_client_ui_primitives_src_client_1dd108a381, unit_f6c41888e28d
    if not _linked_fn_packages_client_ui_primitives_src_client_1dd108a381:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        _linked_fn_packages_client_ui_primitives_src_client_1dd108a381 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_0d95cc3099(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_3c689b7524 = False
def fn_packages_client_ui_primitives_src_client_3c689b7524(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3c689b7524"
    global _linked_fn_packages_client_ui_primitives_src_client_3c689b7524, unit_f6c41888e28d
    if not _linked_fn_packages_client_ui_primitives_src_client_3c689b7524:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        _linked_fn_packages_client_ui_primitives_src_client_3c689b7524 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_679573ddf6(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_eafbffe911 = False
def fn_packages_client_ui_primitives_src_client_eafbffe911(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_eafbffe911"
    global _linked_fn_packages_client_ui_primitives_src_client_eafbffe911, unit_f266a6039d3a
    if not _linked_fn_packages_client_ui_primitives_src_client_eafbffe911:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_9 as unit_f266a6039d3a
        _linked_fn_packages_client_ui_primitives_src_client_eafbffe911 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f266a6039d3a.fn_packages_client_ui_primitives_src_client_ef842c3d8e(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_e1d843b77c = False
def fn_packages_client_ui_primitives_src_client_e1d843b77c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e1d843b77c"
    global _linked_fn_packages_client_ui_primitives_src_client_e1d843b77c, unit_081b22046b3f
    if not _linked_fn_packages_client_ui_primitives_src_client_e1d843b77c:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_8 as unit_081b22046b3f
        _linked_fn_packages_client_ui_primitives_src_client_e1d843b77c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_081b22046b3f.fn_packages_client_ui_primitives_src_client_6d24e780d6(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_025806820a = False
def fn_packages_client_ui_primitives_src_client_025806820a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_025806820a"
    global _linked_fn_packages_client_ui_primitives_src_client_025806820a, unit_0948e71edefb
    if not _linked_fn_packages_client_ui_primitives_src_client_025806820a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_4 as unit_0948e71edefb
        _linked_fn_packages_client_ui_primitives_src_client_025806820a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_0948e71edefb.fn_packages_client_ui_primitives_src_client_d272ddad81(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_cc2100d7da = False
def fn_packages_client_ui_primitives_src_client_cc2100d7da(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_cc2100d7da"
    global _linked_fn_packages_client_ui_primitives_src_client_cc2100d7da, unit_f266a6039d3a
    if not _linked_fn_packages_client_ui_primitives_src_client_cc2100d7da:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_9 as unit_f266a6039d3a
        _linked_fn_packages_client_ui_primitives_src_client_cc2100d7da = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f266a6039d3a.fn_packages_client_ui_primitives_src_client_05a03defef(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_bf87b96a71 = False
def fn_packages_client_ui_primitives_src_client_bf87b96a71(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_bf87b96a71"
    global _linked_fn_packages_client_ui_primitives_src_client_bf87b96a71, unit_0948e71edefb
    if not _linked_fn_packages_client_ui_primitives_src_client_bf87b96a71:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_4 as unit_0948e71edefb
        _linked_fn_packages_client_ui_primitives_src_client_bf87b96a71 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_0948e71edefb.fn_packages_client_ui_primitives_src_client_b80e492d28(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_e0f19b82b8 = False
def fn_packages_client_ui_primitives_src_client_e0f19b82b8(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e0f19b82b8"
    global _linked_fn_packages_client_ui_primitives_src_client_e0f19b82b8, unit_dba4cae28a81
    if not _linked_fn_packages_client_ui_primitives_src_client_e0f19b82b8:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_6 as unit_dba4cae28a81
        _linked_fn_packages_client_ui_primitives_src_client_e0f19b82b8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_dba4cae28a81.fn_packages_client_ui_primitives_src_client_78da45addb(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_packages_client_ui_primitives_src_client_eb503ddafb = False
def fn_packages_client_ui_primitives_src_client_eb503ddafb(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_eb503ddafb"
    global _linked_fn_packages_client_ui_primitives_src_client_eb503ddafb, unit_dba4cae28a81
    if not _linked_fn_packages_client_ui_primitives_src_client_eb503ddafb:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_6 as unit_dba4cae28a81
        _linked_fn_packages_client_ui_primitives_src_client_eb503ddafb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_dba4cae28a81.fn_packages_client_ui_primitives_src_client_c649e4a007(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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
