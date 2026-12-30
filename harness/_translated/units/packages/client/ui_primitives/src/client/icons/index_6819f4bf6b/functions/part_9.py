# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_b46d8152fb = False
def fn_packages_client_ui_primitives_src_client_b46d8152fb(state, local_t2p_l32428_7653f30e9a_0, local_t2p_l32429_ef181589f9_1, local_t2p_l32430_ebe316897b_2, local_t2p_l32431_f147ce93e9_3, local_t2p_l32432_3c46e58a79_4, local_t2p_l32433_f77e54fbd2_5, local_t2p_l32434_45f4f78693_6, local_t2p_l32435_ca2a0c7c3c_7):
    "Generated function: fn_packages_client_ui_primitives_src_client_b46d8152fb"
    global _linked_fn_packages_client_ui_primitives_src_client_b46d8152fb, unit_232313f05355, unit_54c15ed27d95, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8b67329c2df2, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_client_b46d8152fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import jsx_25e8e43c2a as unit_8b67329c2df2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_client_b46d8152fb = True
    with state._heap.frame(state, (local_t2p_l32428_7653f30e9a_0, local_t2p_l32429_ef181589f9_1, local_t2p_l32430_ebe316897b_2, local_t2p_l32431_f147ce93e9_3, local_t2p_l32432_3c46e58a79_4, local_t2p_l32433_f77e54fbd2_5, local_t2p_l32434_45f4f78693_6, local_t2p_l32435_ca2a0c7c3c_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l32435_ca2a0c7c3c_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l32436_60dbf58cea_12 = value_12
                _roots.scopes[-1].append(local_t2p_l32436_60dbf58cea_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = local_t2p_l32436_60dbf58cea_12
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("size")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l32437_94ed65b36e_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l32437_94ed65b36e_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l32437_94ed65b36e_18
                    value_21 = _storage._copy_722c8d56560652(value_20, False)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_22)
                    value_23 = _storage._equal_722c8d56560652(value_21, value_22)
                    if value_23:
                        value_25 = local_t2p_l32428_7653f30e9a_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_24 = value_27
                    else:
                        value_28 = local_t2p_l32437_94ed65b36e_18
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_24 = value_29
                    value_30 = _roots.keep(value_24)
                local_t2p_l32438_8185f3f79c_30 = value_30
                _roots.scopes[-1].append(local_t2p_l32438_8185f3f79c_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l32436_60dbf58cea_12
                value_33 = _storage._copy_722c8d56560652(value_32, False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("className")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l32439_65c1ffdeb4_36 = value_36
                _roots.scopes[-1].append(local_t2p_l32439_65c1ffdeb4_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_38 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_39, value_40, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l32440_cc8c16c2cb_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l32440_cc8c16c2cb_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("jsx")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("react/jsx-runtime")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_45, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l32441_26b49f4e48_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l32441_26b49f4e48_48)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_50 = "svg"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        local_t2p_l32442_ba661b3f2e_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l32442_ba661b3f2e_51)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l32443_ca8201c30a_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l32443_ca8201c30a_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l32443_ca8201c30a_53
                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("width")
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l32438_8185f3f79c_30
                        value_60 = _storage._copy_722c8d56560652(value_59, False)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l32429_ef181589f9_1.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_61, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l32430_ebe316897b_2.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_67, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, value_58, value_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l32443_ca8201c30a_53
                        value_76 = _storage._copy_722c8d56560652(value_75, False)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("height")
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l32438_8185f3f79c_30
                        value_80 = _storage._copy_722c8d56560652(value_79, False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_77, value_78, value_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l32443_ca8201c30a_53
                        value_84 = _storage._copy_722c8d56560652(value_83, False)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("className")
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l32439_65c1ffdeb4_36
                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_85, value_86, value_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l32443_ca8201c30a_53
                        value_92 = _storage._copy_722c8d56560652(value_91, False)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("data-icon")
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l32431_f147ce93e9_3.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_93, value_94, value_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l32443_ca8201c30a_53
                        value_101 = _storage._copy_722c8d56560652(value_100, False)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell("aria-hidden")
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("\"true\"")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_102, value_103, value_106)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = _Vector([], 0)
                        local_t2p_l32444_220a9586b5_108 = _roots.bind(_Cell(value_108))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_110 = _roots.keep(local_t2p_l32444_220a9586b5_108)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("\n      ")
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_111, value_112)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_114 = local_t2p_l32444_220a9586b5_108.get()
                        _stmt_stack[-1].append(value_114)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_115 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_116, value_117, value_118)
                                _stmt_stack[-1].append(value_119)
                                local_t2p_l32445_0251ecfd9c_119 = value_119
                                _roots.scopes[-1].append(local_t2p_l32445_0251ecfd9c_119)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_121 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell("jsx")
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell("react/jsx-runtime")
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_122, value_123, value_124)
                                _stmt_stack[-1].append(value_125)
                                local_t2p_l32446_9d282edb2a_125 = value_125
                                _roots.scopes[-1].append(local_t2p_l32446_9d282edb2a_125)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_127 = "use"
                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                local_t2p_l32447_f68ce979c2_128 = value_128
                                _roots.scopes[-1].append(local_t2p_l32447_f68ce979c2_128)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_130)
                                local_t2p_l32448_072f4452cd_130 = value_130
                                _roots.scopes[-1].append(local_t2p_l32448_072f4452cd_130)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_132 = local_t2p_l32448_072f4452cd_130
                                value_133 = _storage._copy_722c8d56560652(value_132, False)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell("href")
                                _stmt_stack[-1].append(value_135)
                                value_136 = "#"
                                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l32431_f147ce93e9_3.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = ""
                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_144, value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_138, value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_134, value_135, value_151)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_153 = _Vector([], 0)
                                local_t2p_l32449_28b31528b8_153 = value_153
                                _roots.scopes[-1].append(local_t2p_l32449_28b31528b8_153)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_155 = local_t2p_l32446_9d282edb2a_125
                            value_156 = _storage._copy_722c8d56560652(value_155, False)
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = local_t2p_l32445_0251ecfd9c_119
                            value_159 = _storage._copy_722c8d56560652(value_158, False)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            with _roots.heap.scope_context:
                                try:
                                    value_161 = local_t2p_l32447_f68ce979c2_128
                                    value_162 = _storage._copy_722c8d56560652(value_161, False)
                                    value_163 = _Cell(value_162)
                                    value_164 = local_t2p_l32448_072f4452cd_130
                                    value_165 = _storage._copy_722c8d56560652(value_164, False)
                                    value_166 = _Cell(value_165)
                                    value_167 = _Vector([value_163, value_166], 2)
                                    local_t2p_l32450_9aa29f3da6_167 = _roots.bind(_Cell(value_167))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_169 = _roots.keep(local_t2p_l32450_9aa29f3da6_167)
                                value_170 = value_169
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_157, value_160, value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = value_172
                        value_174 = value_114.capacity
                        try:
                            value_114.cells.append(_Cell(value_173))
                            value_175 = len(value_114.cells)
                            value_114.capacity = value_174 if value_175 <= value_174 else max(value_175, max(1, value_174 * 2))
                            if value_114.capacity != value_174:
                                value_114.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_176 = _roots.keep(local_t2p_l32444_220a9586b5_108)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("\n    ")
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_177, value_178)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_180 = local_t2p_l32443_ca8201c30a_53
                        value_181 = _storage._copy_722c8d56560652(value_180, False)
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell("children")
                        _stmt_stack[-1].append(value_183)
                        value_184 = local_t2p_l32444_220a9586b5_108.get()
                        _stmt_stack[-1].append(value_184)
                        if 0 < 0 or 0 >= len(value_184.cells):
                            raise PortableFault(1, None)
                        value_185 = value_184.cells[0].get()
                        _stmt_stack[-1].append(value_185)
                        value_186 = _storage._copy_722c8d56560652(value_185, False)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_182, value_183, value_187)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = local_t2p_l32441_26b49f4e48_48
                    value_190 = _storage._copy_722c8d56560652(value_189, False)
                    _stmt_stack[-1].append(value_190)
                    value_191 = _Cell(value_190)
                    _stmt_stack[-1].append(value_191)
                    value_192 = local_t2p_l32440_cc8c16c2cb_42
                    value_193 = _storage._copy_722c8d56560652(value_192, False)
                    _stmt_stack[-1].append(value_193)
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    with _roots.heap.scope_context:
                        try:
                            value_195 = local_t2p_l32442_ba661b3f2e_51
                            value_196 = _storage._copy_722c8d56560652(value_195, False)
                            value_197 = _Cell(value_196)
                            value_198 = local_t2p_l32443_ca8201c30a_53
                            value_199 = _storage._copy_722c8d56560652(value_198, False)
                            value_200 = _Cell(value_199)
                            value_201 = _Vector([value_197, value_200], 2)
                            local_t2p_l32451_4ea32585a0_201 = _roots.bind(_Cell(value_201))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_203 = _roots.keep(local_t2p_l32451_4ea32585a0_201)
                        value_204 = value_203
                    value_205 = _Cell(value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_191, value_194, value_205)
                    _stmt_stack[-1].append(value_206)
                    value_207 = value_206
                _roots.operands[0].append(value_207)
                return value_207
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_ui_primitives_src_client_835267a19b = False
def fn_packages_client_ui_primitives_src_client_835267a19b(state, local_t2p_l32460_be0410ac59_0, local_t2p_l32461_c1aaa47ce5_1, local_t2p_l32462_92bbfb3380_2, local_t2p_l32463_395af61d22_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_835267a19b"
    global _linked_fn_packages_client_ui_primitives_src_client_835267a19b, unit_51fda80c043a, unit_f480ebba927c
    if not _linked_fn_packages_client_ui_primitives_src_client_835267a19b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_7 as unit_f480ebba927c
        _linked_fn_packages_client_ui_primitives_src_client_835267a19b = True
    with state._heap.frame(state, (local_t2p_l32460_be0410ac59_0, local_t2p_l32461_c1aaa47ce5_1, local_t2p_l32462_92bbfb3380_2, local_t2p_l32463_395af61d22_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32461_c1aaa47ce5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32463_395af61d22_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32460_be0410ac59_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32463_395af61d22_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l32463_395af61d22_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_730ae70bc5(state, value_7, value_9, value_12, value_17, value_22)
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

_linked_fn_packages_client_ui_primitives_src_client_6f208222c9 = False
def fn_packages_client_ui_primitives_src_client_6f208222c9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_6f208222c9"
    global _linked_fn_packages_client_ui_primitives_src_client_6f208222c9, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_6f208222c9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_6f208222c9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_793a13715d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_2e6d53147d = False
def fn_packages_client_ui_primitives_src_client_2e6d53147d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2e6d53147d"
    global _linked_fn_packages_client_ui_primitives_src_client_2e6d53147d, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_2e6d53147d:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_2e6d53147d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_bced9d7f8a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_52a5a7fc1b = False
def fn_packages_client_ui_primitives_src_client_52a5a7fc1b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_52a5a7fc1b"
    global _linked_fn_packages_client_ui_primitives_src_client_52a5a7fc1b, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_52a5a7fc1b:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_52a5a7fc1b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_5958647357.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_6fdb14e8a1 = False
def fn_packages_client_ui_primitives_src_client_6fdb14e8a1(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_6fdb14e8a1"
    global _linked_fn_packages_client_ui_primitives_src_client_6fdb14e8a1, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_6fdb14e8a1:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_6fdb14e8a1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_1fbc6bb253.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_7f1f404971 = False
def fn_packages_client_ui_primitives_src_client_7f1f404971(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7f1f404971"
    global _linked_fn_packages_client_ui_primitives_src_client_7f1f404971, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_7f1f404971:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_7f1f404971 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_f7c17b449e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_4f58308afa = False
def fn_packages_client_ui_primitives_src_client_4f58308afa(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4f58308afa"
    global _linked_fn_packages_client_ui_primitives_src_client_4f58308afa, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_4f58308afa:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_4f58308afa = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_f128372150.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_0d90b82703 = False
def fn_packages_client_ui_primitives_src_client_0d90b82703(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0d90b82703"
    global _linked_fn_packages_client_ui_primitives_src_client_0d90b82703, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_0d90b82703:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_0d90b82703 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_df5c53b694.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_bbc6716860 = False
def fn_packages_client_ui_primitives_src_client_bbc6716860(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_bbc6716860"
    global _linked_fn_packages_client_ui_primitives_src_client_bbc6716860, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_bbc6716860:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_bbc6716860 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_92aff36e54.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_94a19b87fc = False
def fn_packages_client_ui_primitives_src_client_94a19b87fc(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_94a19b87fc"
    global _linked_fn_packages_client_ui_primitives_src_client_94a19b87fc, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_94a19b87fc:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_94a19b87fc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_9b99928302.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_a5e2e8c0a9 = False
def fn_packages_client_ui_primitives_src_client_a5e2e8c0a9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a5e2e8c0a9"
    global _linked_fn_packages_client_ui_primitives_src_client_a5e2e8c0a9, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_a5e2e8c0a9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_a5e2e8c0a9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_0eeb68c5cd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9949070bff = False
def fn_packages_client_ui_primitives_src_client_9949070bff(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9949070bff"
    global _linked_fn_packages_client_ui_primitives_src_client_9949070bff, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_9949070bff:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_9949070bff = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_12bb4ef3f6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_81e1fbaa51 = False
def fn_packages_client_ui_primitives_src_client_81e1fbaa51(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_81e1fbaa51"
    global _linked_fn_packages_client_ui_primitives_src_client_81e1fbaa51, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_81e1fbaa51:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_81e1fbaa51 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_833e70d6ed.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_8f1d3a61dc = False
def fn_packages_client_ui_primitives_src_client_8f1d3a61dc(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8f1d3a61dc"
    global _linked_fn_packages_client_ui_primitives_src_client_8f1d3a61dc, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8f1d3a61dc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8f1d3a61dc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconSearchOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_e69357e74a = False
def fn_packages_client_ui_primitives_src_client_e69357e74a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e69357e74a"
    global _linked_fn_packages_client_ui_primitives_src_client_e69357e74a, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_e69357e74a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_e69357e74a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconRefreshOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_1216eebaae = False
def fn_packages_client_ui_primitives_src_client_1216eebaae(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1216eebaae"
    global _linked_fn_packages_client_ui_primitives_src_client_1216eebaae, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1216eebaae:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1216eebaae = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconTrashOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_ef842c3d8e = False
def fn_packages_client_ui_primitives_src_client_ef842c3d8e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_ef842c3d8e"
    global _linked_fn_packages_client_ui_primitives_src_client_ef842c3d8e, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_ef842c3d8e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_ef842c3d8e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconPaperPlaneOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_534df5c88e = False
def fn_packages_client_ui_primitives_src_client_534df5c88e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_534df5c88e"
    global _linked_fn_packages_client_ui_primitives_src_client_534df5c88e, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_534df5c88e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_534df5c88e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconArrowBigUpOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_7e2c3e264c = False
def fn_packages_client_ui_primitives_src_client_7e2c3e264c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7e2c3e264c"
    global _linked_fn_packages_client_ui_primitives_src_client_7e2c3e264c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_7e2c3e264c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_7e2c3e264c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconProjectAddOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_b4191220c9 = False
def fn_packages_client_ui_primitives_src_client_b4191220c9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b4191220c9"
    global _linked_fn_packages_client_ui_primitives_src_client_b4191220c9, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_b4191220c9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_b4191220c9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconLightOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_8e694d437c = False
def fn_packages_client_ui_primitives_src_client_8e694d437c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8e694d437c"
    global _linked_fn_packages_client_ui_primitives_src_client_8e694d437c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8e694d437c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8e694d437c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconGaugeOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_c563b7f162 = False
def fn_packages_client_ui_primitives_src_client_c563b7f162(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c563b7f162"
    global _linked_fn_packages_client_ui_primitives_src_client_c563b7f162, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_c563b7f162:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_c563b7f162 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconWrapLinesOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_cff4ecf7ae = False
def fn_packages_client_ui_primitives_src_client_cff4ecf7ae(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_cff4ecf7ae"
    global _linked_fn_packages_client_ui_primitives_src_client_cff4ecf7ae, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_cff4ecf7ae:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_cff4ecf7ae = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconCompareSplitOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_af9bd61590 = False
def fn_packages_client_ui_primitives_src_client_af9bd61590(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_af9bd61590"
    global _linked_fn_packages_client_ui_primitives_src_client_af9bd61590, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_af9bd61590:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_af9bd61590 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconPinFillRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_05a03defef = False
def fn_packages_client_ui_primitives_src_client_05a03defef(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_05a03defef"
    global _linked_fn_packages_client_ui_primitives_src_client_05a03defef, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_05a03defef:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_05a03defef = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconDragHandleOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_f87df3aefa = False
def fn_packages_client_ui_primitives_src_client_f87df3aefa(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_f87df3aefa"
    global _linked_fn_packages_client_ui_primitives_src_client_f87df3aefa, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_f87df3aefa:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_f87df3aefa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_627276028a(state)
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

_linked_fn_packages_client_ui_primitives_src_client_48098fcae1 = False
def fn_packages_client_ui_primitives_src_client_48098fcae1(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_48098fcae1"
    global _linked_fn_packages_client_ui_primitives_src_client_48098fcae1, unit_6ee698fc4cdd
    if not _linked_fn_packages_client_ui_primitives_src_client_48098fcae1:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_f as unit_6ee698fc4cdd
        _linked_fn_packages_client_ui_primitives_src_client_48098fcae1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_9ba61507ab(state)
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

_linked_fn_packages_client_ui_primitives_src_client_70c6aa183b = False
def fn_packages_client_ui_primitives_src_client_70c6aa183b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_70c6aa183b"
    global _linked_fn_packages_client_ui_primitives_src_client_70c6aa183b, unit_081b22046b3f
    if not _linked_fn_packages_client_ui_primitives_src_client_70c6aa183b:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_8 as unit_081b22046b3f
        _linked_fn_packages_client_ui_primitives_src_client_70c6aa183b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_081b22046b3f.fn_packages_client_ui_primitives_src_client_90882cc739(state)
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

_linked_fn_packages_client_ui_primitives_src_client_a7afdbef08 = False
def fn_packages_client_ui_primitives_src_client_a7afdbef08(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a7afdbef08"
    global _linked_fn_packages_client_ui_primitives_src_client_a7afdbef08, unit_5664c150485b
    if not _linked_fn_packages_client_ui_primitives_src_client_a7afdbef08:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_0 as unit_5664c150485b
        _linked_fn_packages_client_ui_primitives_src_client_a7afdbef08 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5664c150485b.fn_packages_client_ui_primitives_src_client_1a86c1c90a(state)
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

_linked_fn_packages_client_ui_primitives_src_client_d92d5ecfc5 = False
def fn_packages_client_ui_primitives_src_client_d92d5ecfc5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d92d5ecfc5"
    global _linked_fn_packages_client_ui_primitives_src_client_d92d5ecfc5, unit_5664c150485b
    if not _linked_fn_packages_client_ui_primitives_src_client_d92d5ecfc5:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_0 as unit_5664c150485b
        _linked_fn_packages_client_ui_primitives_src_client_d92d5ecfc5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5664c150485b.fn_packages_client_ui_primitives_src_client_6ff1caf9c6(state)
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

_linked_fn_packages_client_ui_primitives_src_client_e10c55ff8c = False
def fn_packages_client_ui_primitives_src_client_e10c55ff8c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e10c55ff8c"
    global _linked_fn_packages_client_ui_primitives_src_client_e10c55ff8c, unit_ee4fbccb8fe4
    if not _linked_fn_packages_client_ui_primitives_src_client_e10c55ff8c:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_d as unit_ee4fbccb8fe4
        _linked_fn_packages_client_ui_primitives_src_client_e10c55ff8c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ee4fbccb8fe4.fn_packages_client_ui_primitives_src_client_843e1083eb(state)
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

_linked_fn_packages_client_ui_primitives_src_client_72185aca63 = False
def fn_packages_client_ui_primitives_src_client_72185aca63(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_72185aca63"
    global _linked_fn_packages_client_ui_primitives_src_client_72185aca63, unit_f6c41888e28d
    if not _linked_fn_packages_client_ui_primitives_src_client_72185aca63:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        _linked_fn_packages_client_ui_primitives_src_client_72185aca63 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_7928702329(state)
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

_linked_fn_packages_client_ui_primitives_src_client_440bc83227 = False
def fn_packages_client_ui_primitives_src_client_440bc83227(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_440bc83227"
    global _linked_fn_packages_client_ui_primitives_src_client_440bc83227, unit_e4775c2942e2
    if not _linked_fn_packages_client_ui_primitives_src_client_440bc83227:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        _linked_fn_packages_client_ui_primitives_src_client_440bc83227 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_6181cddf3d(state)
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

def fn_packages_client_ui_primitives_src_client_4c809117d3(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4c809117d3"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_e69357e74a(state)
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

_linked_fn_packages_client_ui_primitives_src_client_c1d48402af = False
def fn_packages_client_ui_primitives_src_client_c1d48402af(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c1d48402af"
    global _linked_fn_packages_client_ui_primitives_src_client_c1d48402af, unit_081b22046b3f
    if not _linked_fn_packages_client_ui_primitives_src_client_c1d48402af:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_8 as unit_081b22046b3f
        _linked_fn_packages_client_ui_primitives_src_client_c1d48402af = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_081b22046b3f.fn_packages_client_ui_primitives_src_client_42be0cf2dc(state)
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

_linked_fn_packages_client_ui_primitives_src_client_934332bd01 = False
def fn_packages_client_ui_primitives_src_client_934332bd01(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_934332bd01"
    global _linked_fn_packages_client_ui_primitives_src_client_934332bd01, unit_dba4cae28a81
    if not _linked_fn_packages_client_ui_primitives_src_client_934332bd01:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_6 as unit_dba4cae28a81
        _linked_fn_packages_client_ui_primitives_src_client_934332bd01 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_dba4cae28a81.fn_packages_client_ui_primitives_src_client_bfd5f2db6d(state)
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

_linked_fn_packages_client_ui_primitives_src_client_44acb49077 = False
def fn_packages_client_ui_primitives_src_client_44acb49077(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_44acb49077"
    global _linked_fn_packages_client_ui_primitives_src_client_44acb49077, unit_9535f770e89c
    if not _linked_fn_packages_client_ui_primitives_src_client_44acb49077:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_2 as unit_9535f770e89c
        _linked_fn_packages_client_ui_primitives_src_client_44acb49077 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9535f770e89c.fn_packages_client_ui_primitives_src_client_a902d34a8a(state)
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

_linked_fn_packages_client_ui_primitives_src_client_eee9de9b8f = False
def fn_packages_client_ui_primitives_src_client_eee9de9b8f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_eee9de9b8f"
    global _linked_fn_packages_client_ui_primitives_src_client_eee9de9b8f, unit_9535f770e89c
    if not _linked_fn_packages_client_ui_primitives_src_client_eee9de9b8f:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_2 as unit_9535f770e89c
        _linked_fn_packages_client_ui_primitives_src_client_eee9de9b8f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9535f770e89c.fn_packages_client_ui_primitives_src_client_3297cbbda1(state)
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

_linked_fn_packages_client_ui_primitives_src_client_e58b59820a = False
def fn_packages_client_ui_primitives_src_client_e58b59820a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e58b59820a"
    global _linked_fn_packages_client_ui_primitives_src_client_e58b59820a, unit_e4775c2942e2
    if not _linked_fn_packages_client_ui_primitives_src_client_e58b59820a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        _linked_fn_packages_client_ui_primitives_src_client_e58b59820a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_daf3f9157c(state)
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

_linked_fn_packages_client_ui_primitives_src_client_64be61499a = False
def fn_packages_client_ui_primitives_src_client_64be61499a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_64be61499a"
    global _linked_fn_packages_client_ui_primitives_src_client_64be61499a, unit_6ee698fc4cdd
    if not _linked_fn_packages_client_ui_primitives_src_client_64be61499a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_f as unit_6ee698fc4cdd
        _linked_fn_packages_client_ui_primitives_src_client_64be61499a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_cb48596250(state)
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

_linked_fn_packages_client_ui_primitives_src_client_4c4ecb19a0 = False
def fn_packages_client_ui_primitives_src_client_4c4ecb19a0(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4c4ecb19a0"
    global _linked_fn_packages_client_ui_primitives_src_client_4c4ecb19a0, unit_9b6ba05ace08
    if not _linked_fn_packages_client_ui_primitives_src_client_4c4ecb19a0:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_c as unit_9b6ba05ace08
        _linked_fn_packages_client_ui_primitives_src_client_4c4ecb19a0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9b6ba05ace08.fn_packages_client_ui_primitives_src_client_1ac03af03f(state)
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

_linked_fn_packages_client_ui_primitives_src_client_b84499ba7f = False
def fn_packages_client_ui_primitives_src_client_b84499ba7f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b84499ba7f"
    global _linked_fn_packages_client_ui_primitives_src_client_b84499ba7f, unit_9b6ba05ace08
    if not _linked_fn_packages_client_ui_primitives_src_client_b84499ba7f:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_c as unit_9b6ba05ace08
        _linked_fn_packages_client_ui_primitives_src_client_b84499ba7f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9b6ba05ace08.fn_packages_client_ui_primitives_src_client_06441dc163(state)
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

_linked_fn_packages_client_ui_primitives_src_client_84c18e76eb = False
def fn_packages_client_ui_primitives_src_client_84c18e76eb(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_84c18e76eb"
    global _linked_fn_packages_client_ui_primitives_src_client_84c18e76eb, unit_f480ebba927c
    if not _linked_fn_packages_client_ui_primitives_src_client_84c18e76eb:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_7 as unit_f480ebba927c
        _linked_fn_packages_client_ui_primitives_src_client_84c18e76eb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_c88e7fb126(state)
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

_linked_fn_packages_client_ui_primitives_src_client_84fcb3ded9 = False
def fn_packages_client_ui_primitives_src_client_84fcb3ded9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_84fcb3ded9"
    global _linked_fn_packages_client_ui_primitives_src_client_84fcb3ded9, unit_0948e71edefb
    if not _linked_fn_packages_client_ui_primitives_src_client_84fcb3ded9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_4 as unit_0948e71edefb
        _linked_fn_packages_client_ui_primitives_src_client_84fcb3ded9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_0948e71edefb.fn_packages_client_ui_primitives_src_client_9bd871bb90(state)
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

_linked_fn_packages_client_ui_primitives_src_client_7498cd8ae0 = False
def fn_packages_client_ui_primitives_src_client_7498cd8ae0(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7498cd8ae0"
    global _linked_fn_packages_client_ui_primitives_src_client_7498cd8ae0, unit_9535f770e89c
    if not _linked_fn_packages_client_ui_primitives_src_client_7498cd8ae0:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_2 as unit_9535f770e89c
        _linked_fn_packages_client_ui_primitives_src_client_7498cd8ae0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9535f770e89c.fn_packages_client_ui_primitives_src_client_dc6c55bcc6(state)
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

_linked_fn_packages_client_ui_primitives_src_client_81449bcd18 = False
def fn_packages_client_ui_primitives_src_client_81449bcd18(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_81449bcd18"
    global _linked_fn_packages_client_ui_primitives_src_client_81449bcd18, unit_e4775c2942e2
    if not _linked_fn_packages_client_ui_primitives_src_client_81449bcd18:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        _linked_fn_packages_client_ui_primitives_src_client_81449bcd18 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_92050e0a51(state)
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

_linked_fn_packages_client_ui_primitives_src_client_3840d522fd = False
def fn_packages_client_ui_primitives_src_client_3840d522fd(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3840d522fd"
    global _linked_fn_packages_client_ui_primitives_src_client_3840d522fd, unit_6ee698fc4cdd
    if not _linked_fn_packages_client_ui_primitives_src_client_3840d522fd:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_f as unit_6ee698fc4cdd
        _linked_fn_packages_client_ui_primitives_src_client_3840d522fd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6ee698fc4cdd.fn_packages_client_ui_primitives_src_client_dfe48674ce(state)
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
