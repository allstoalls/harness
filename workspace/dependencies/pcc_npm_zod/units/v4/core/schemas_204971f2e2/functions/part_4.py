# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e70a940d9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_e70a940d9f(state, local_t2p_l433_9754cc4ce1_0, local_t2p_l434_82ee72bd7a_1, local_t2p_l435_db9aa165d2_2, local_t2p_l436_f9299e6a57_3, local_t2p_l437_889804e607_4, local_t2p_l438_aa2616c465_5, local_t2p_l439_3c123da189_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e70a940d9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e70a940d9f, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b2f09dbb9d56, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e70a940d9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e70a940d9f = True
    with state._heap.frame(state, (local_t2p_l433_9754cc4ce1_0, local_t2p_l434_82ee72bd7a_1, local_t2p_l435_db9aa165d2_2, local_t2p_l436_f9299e6a57_3, local_t2p_l437_889804e607_4, local_t2p_l438_aa2616c465_5, local_t2p_l439_3c123da189_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("nonaborted")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l440_8d797c0d3a_10 = value_10
                _roots.scopes[-1].append(local_t2p_l440_8d797c0d3a_10)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l436_f9299e6a57_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l441_8510a59661_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l441_8510a59661_14.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(0.0)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_17, value_18)
                        local_t2p_l442_981916214f_19 = value_19
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_23 = local_t2p_l442_981916214f_19
                                            value_24 = value_23 >= 0.0
                                            value_25 = value_24
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_25:
                                            break
                                        try:
                                            def value_26():
                                                nonlocal local_t2p_l442_981916214f_19
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_27 = local_t2p_l441_8510a59661_14.get()
                                                        _stmt_stack[-1].append(value_27)
                                                        value_28 = _Cell(value_27)
                                                        _stmt_stack[-1].append(value_28)
                                                        value_29 = local_t2p_l442_981916214f_19
                                                        value_30 = _Cell(value_29)
                                                        _stmt_stack[-1].append(value_30)
                                                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_28, value_30)
                                                        _stmt_stack[-1].append(value_31)
                                                        local_t2p_l443_7cdff1acde_31 = value_31
                                                        _roots.scopes[-1].append(local_t2p_l443_7cdff1acde_31)
                                                    with _roots.heap.statement_context:
                                                        value_33 = local_t2p_l443_7cdff1acde_31
                                                        value_34 = _Cell(value_33)
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell("issues")
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                                        _stmt_stack[-1].append(value_36)
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = _Cell("length")
                                                        _stmt_stack[-1].append(value_38)
                                                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = _Cell(value_39)
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = 0.0
                                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_40, value_43)
                                                        value_45 = value_44
                                                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = _Cell(value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                                                        if value_48:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_49 = local_t2p_l437_889804e607_4.get()
                                                                        local_t2p_l444_0c7325cf67_49 = value_49
                                                                        _roots.scopes[-1].append(local_t2p_l444_0c7325cf67_49)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    try:
                                                                        value_51 = "value"
                                                                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                                                        local_t2p_l445_8af2c7bced_52 = value_52
                                                                        _roots.scopes[-1].append(local_t2p_l445_8af2c7bced_52)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_54 = local_t2p_l443_7cdff1acde_31
                                                                            value_55 = _Cell(value_54)
                                                                            _stmt_stack[-1].append(value_55)
                                                                            value_56 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_56)
                                                                            value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                                                                            _stmt_stack[-1].append(value_57)
                                                                            local_t2p_l446_a340583acc_57 = value_57
                                                                            _roots.scopes[-1].append(local_t2p_l446_a340583acc_57)
                                                                        with _roots.heap.statement_context:
                                                                            value_59 = local_t2p_l444_0c7325cf67_49
                                                                            value_60 = _Cell(value_59)
                                                                            _stmt_stack[-1].append(value_60)
                                                                            value_61 = local_t2p_l445_8af2c7bced_52
                                                                            value_62 = _Cell(value_61)
                                                                            _stmt_stack[-1].append(value_62)
                                                                            value_63 = local_t2p_l446_a340583acc_57
                                                                            value_64 = _Cell(value_63)
                                                                            _stmt_stack[-1].append(value_64)
                                                                            value_65 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_65)
                                                                            value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_60, value_62, value_64, value_65)
                                                                        value_67 = local_t2p_l446_a340583acc_57
                                                                        value_68 = value_67
                                                                    value_69 = _roots.keep(value_68)
                                                            with _roots.heap.statement_context:
                                                                value_70 = local_t2p_l437_889804e607_4.get()
                                                                _stmt_stack[-1].append(value_70)
                                                                raise _Return(value_70)
                                                        else:
                                                            pass
                                            value_26()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_71():
                                                nonlocal local_t2p_l442_981916214f_19
                                                _stmt_stack.append([])
                                                try:
                                                    value_72 = local_t2p_l441_8510a59661_14.get()
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = local_t2p_l442_981916214f_19
                                                    value_75 = value_74 + 1.0
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_73, value_76)
                                                    local_t2p_l442_981916214f_19 = value_77
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_71()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_22:
                                if value_22.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l447_55e12650b7_77 = _roots.bind(_Cell(value_22.value))
                                        with _roots.heap.statement_context:
                                            value_79 = None
                                            try:
                                                try:
                                                    def value_81():
                                                        nonlocal local_t2p_l442_981916214f_19
                                                        with _roots.heap.statement_context:
                                                            value_82 = local_t2p_l441_8510a59661_14.get()
                                                            _stmt_stack[-1].append(value_82)
                                                            value_83 = _Cell(value_82)
                                                            _stmt_stack[-1].append(value_83)
                                                            value_84 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_83)
                                                    value_81()
                                                except _Thrown as value_80:
                                                    if value_80.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l448_5962b1b3fa_84 = _roots.bind(_Cell(value_80.value))
                                                    else:
                                                        raise
                                            except BaseException as value_80:
                                                value_79 = value_80
                                            if not isinstance(value_79, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_79):
                                                        pass
                                                except BaseException as value_80:
                                                    value_79 = value_80
                                            if value_79 is not None:
                                                raise value_79
                                        _stmt_stack.append([])
                                        try:
                                            value_86 = local_t2p_l447_55e12650b7_77.get()
                                            _stmt_stack[-1].append(value_86)
                                            raise _Thrown("_exception_e18b50ad06c684", value_86, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_22:
                            value_21 = value_22
                        if not isinstance(value_21, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_21):
                                    _stmt_stack.append([])
                                    try:
                                        value_87 = local_t2p_l441_8510a59661_14.get()
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_88)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_22:
                                value_21 = value_22
                        if value_21 is not None:
                            raise value_21
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l440_8d797c0d3a_10
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                with _roots.heap.scope_context:
                    try:
                        value_92 = local_t2p_l436_f9299e6a57_3.get()
                        local_t2p_l449_a4336b834a_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l449_a4336b834a_92)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l449_a4336b834a_92
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = "filter"
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_95, value_98)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l450_ac16e4845a_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l450_ac16e4845a_99)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l449_a4336b834a_92
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = local_t2p_l450_ac16e4845a_99
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_102, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l451_be64301109_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l451_be64301109_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_107 = local_t2p_l451_be64301109_105
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = local_t2p_l449_a4336b834a_92
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = local_t2p_l450_ac16e4845a_99
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_113 = _Cell("")
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(1.0)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell("(r) => !util.aborted(r)")
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(False)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(True)
                            _stmt_stack[-1].append(value_117)
                            def value_118():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ae0b9ab5eb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_118()
                                return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ae0b9ab5eb, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ae0b9ab5eb), (state, ))
                            value_119 = _roots.keep(value_118())
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_113, value_114, value_115, value_116, value_117, value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _roots.keep(_Vector([value_122], 1))
                            local_t2p_l452_bb5b1c697e_123 = _roots.bind(_Cell(value_123))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_125 = _roots.keep(local_t2p_l452_bb5b1c697e_123)
                        value_126 = value_125
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_108, value_110, value_112, value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = value_128
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_130)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_132 = local_t2p_l440_8d797c0d3a_10
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("length")
                _stmt_stack[-1].append(value_136)
                value_137 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = 1.0
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_139,))
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_138, value_141)
                value_143 = value_142
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_143,))
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_145)
                if value_146:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_147 = local_t2p_l437_889804e607_4.get()
                                local_t2p_l453_89415d9cf4_147 = value_147
                                _roots.scopes[-1].append(local_t2p_l453_89415d9cf4_147)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_149 = "value"
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                local_t2p_l454_5c168e2a85_150 = value_150
                                _roots.scopes[-1].append(local_t2p_l454_5c168e2a85_150)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_152 = local_t2p_l440_8d797c0d3a_10
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = 0.0
                                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_156,))
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_155, value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell("value")
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_160, value_161)
                                    _stmt_stack[-1].append(value_162)
                                    local_t2p_l455_0676711305_162 = value_162
                                    _roots.scopes[-1].append(local_t2p_l455_0676711305_162)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_164 = local_t2p_l453_89415d9cf4_147
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = local_t2p_l454_5c168e2a85_150
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = local_t2p_l455_0676711305_162
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(True)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_165, value_167, value_169, value_170)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_172 = local_t2p_l455_0676711305_162
                                value_173 = value_172
                            value_174 = _roots.keep(value_173)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l440_8d797c0d3a_10
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = 0.0
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_179,))
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_178, value_181)
                        _stmt_stack[-1].append(value_182)
                        raise _Return(value_182)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l437_889804e607_4.get()
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("issues")
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_184, value_185)
                        _stmt_stack[-1].append(value_186)
                        local_t2p_l456_b9221b7e47_186 = value_186
                        _roots.scopes[-1].append(local_t2p_l456_b9221b7e47_186)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_188 = local_t2p_l456_b9221b7e47_186
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = "push"
                        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_189, value_192)
                        _stmt_stack[-1].append(value_193)
                        local_t2p_l457_5c93c63624_193 = value_193
                        _roots.scopes[-1].append(local_t2p_l457_5c93c63624_193)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_195 = local_t2p_l456_b9221b7e47_186
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = local_t2p_l457_5c93c63624_193
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_196, value_198)
                        _stmt_stack[-1].append(value_199)
                        local_t2p_l458_738c2d6f83_199 = value_199
                        _roots.scopes[-1].append(local_t2p_l458_738c2d6f83_199)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_201 = local_t2p_l458_738c2d6f83_199
                    value_202 = _Cell(value_201)
                    _stmt_stack[-1].append(value_202)
                    value_203 = local_t2p_l456_b9221b7e47_186
                    value_204 = _Cell(value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = local_t2p_l457_5c93c63624_193
                    value_206 = _Cell(value_205)
                    _stmt_stack[-1].append(value_206)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_207 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_207)
                                    local_t2p_l459_f025a8fe43_207 = value_207
                                    _roots.scopes[-1].append(local_t2p_l459_f025a8fe43_207)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_209 = local_t2p_l459_f025a8fe43_207
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell("code")
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = "invalid_union"
                                    value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_210, value_211, value_214)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_216 = local_t2p_l459_f025a8fe43_207
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell("input")
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = local_t2p_l437_889804e607_4.get()
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell("value")
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_220, value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = _Cell(value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_217, value_218, value_223)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_225 = local_t2p_l459_f025a8fe43_207
                                    value_226 = _Cell(value_225)
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = _Cell("inst")
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = local_t2p_l438_aa2616c465_5.get()
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_226, value_227, value_229)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_231 = local_t2p_l459_f025a8fe43_207
                                    value_232 = _Cell(value_231)
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = _Cell("errors")
                                    _stmt_stack[-1].append(value_233)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_234 = local_t2p_l436_f9299e6a57_3.get()
                                            local_t2p_l460_9b507ad7c4_234 = value_234
                                            _roots.scopes[-1].append(local_t2p_l460_9b507ad7c4_234)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_236 = local_t2p_l460_9b507ad7c4_234
                                            value_237 = _Cell(value_236)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = "map"
                                            value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = _Cell(value_239)
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_237, value_240)
                                            _stmt_stack[-1].append(value_241)
                                            local_t2p_l461_2459c399db_241 = value_241
                                            _roots.scopes[-1].append(local_t2p_l461_2459c399db_241)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_243 = local_t2p_l460_9b507ad7c4_234
                                            value_244 = _Cell(value_243)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = local_t2p_l461_2459c399db_241
                                            value_246 = _Cell(value_245)
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_244, value_246)
                                            _stmt_stack[-1].append(value_247)
                                            local_t2p_l462_8dbc4a143e_247 = value_247
                                            _roots.scopes[-1].append(local_t2p_l462_8dbc4a143e_247)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_249 = local_t2p_l462_8dbc4a143e_247
                                        value_250 = _Cell(value_249)
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = local_t2p_l460_9b507ad7c4_234
                                        value_252 = _Cell(value_251)
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = local_t2p_l461_2459c399db_241
                                        value_254 = _Cell(value_253)
                                        _stmt_stack[-1].append(value_254)
                                        def value_255():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_256 = _Cell("")
                                                    _stmt_stack[-1].append(value_256)
                                                    value_257 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = _Cell("(result) => result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config()))")
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = _Cell(False)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = _Cell(True)
                                                    _stmt_stack[-1].append(value_260)
                                                    value_261 = local_t2p_l439_3c123da189_6.get()
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = _Cell(value_261)
                                                    _stmt_stack[-1].append(value_262)
                                                    def value_263(capture0):
                                                        def invoke(argument1, argument2, argument3, argument4):
                                                            return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_3f2a39e42c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                        def clone():
                                                            value_264 = capture0.get()
                                                            value_265 = _storage._copy_e18b50ad06c684(value_264, True)
                                                            value_266 = _Cell(value_265)
                                                            return value_263(value_266)
                                                        return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_3f2a39e42c, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_3f2a39e42c), (state, capture0,))
                                                    value_267 = _roots.keep(value_263(value_262))
                                                    value_268 = _Cell(value_267)
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_256, value_257, value_258, value_259, value_260, value_268)
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = _Cell(value_269)
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = _roots.keep(_Vector([value_270], 1))
                                                    local_t2p_l463_04970c883d_271 = _roots.bind(_Cell(value_271))
                                                value_273 = _roots.keep(local_t2p_l463_04970c883d_271)
                                                value_274 = value_273
                                            return value_274
                                        value_275 = _roots.keep(value_255())
                                        value_276 = _Cell(value_275)
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_250, value_252, value_254, value_276)
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = value_277
                                    value_279 = _Cell(value_278)
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_232, value_233, value_279)
                                value_281 = local_t2p_l459_f025a8fe43_207
                                value_282 = value_281
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = _roots.keep(_Vector([value_283], 1))
                            local_t2p_l464_06b95a23fa_284 = _roots.bind(_Cell(value_284))
                        value_286 = _roots.keep(local_t2p_l464_06b95a23fa_284)
                        value_287 = value_286
                    value_288 = _Cell(value_287)
                    _stmt_stack[-1].append(value_288)
                    value_289 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_202, value_204, value_206, value_288)
                    _stmt_stack[-1].append(value_289)
                    value_290 = value_289
            _stmt_stack.append([])
            try:
                value_291 = local_t2p_l437_889804e607_4.get()
                _stmt_stack[-1].append(value_291)
                raise _Return(value_291)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_292)
                raise _Return(value_292)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_69b4d7ba09 = False
def fn____npm_cache_packages_e149b34141797f1bdf_69b4d7ba09(state, local_t2p_l635_82f0ee5a18_0, local_t2p_l636_6650c94c34_1, local_t2p_l637_47b830c661_2, local_t2p_l638_6444e06f1d_3, local_t2p_l639_d53044111a_4, local_t2p_l640_85f8367caa_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69b4d7ba09"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69b4d7ba09, unit_0cc707b6e6a3, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4232b63ffcb1, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_af5bb352bec5, unit_b2f09dbb9d56, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f22fe843b75e, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69b4d7ba09:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69b4d7ba09 = True
    with state._heap.frame(state, (local_t2p_l635_82f0ee5a18_0, local_t2p_l636_6650c94c34_1, local_t2p_l637_47b830c661_2, local_t2p_l638_6444e06f1d_3, local_t2p_l639_d53044111a_4, local_t2p_l640_85f8367caa_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("unrecKeys")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l641_85da2fe7a1_9 = value_9
                _roots.scopes[-1].append(local_t2p_l641_85da2fe7a1_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("unrecIssue")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l642_998f1173c8_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("keyIssues")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l643_9b82357b6d_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("collect")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l644_1fb6468999_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("bothKeys")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l645_e74e9d1d11_25 = value_25
                _roots.scopes[-1].append(local_t2p_l645_e74e9d1d11_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = _Cell("merged")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l646_9f9576e58c_29 = value_29
                _roots.scopes[-1].append(local_t2p_l646_9f9576e58c_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l641_85da2fe7a1_9
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("Map")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = _Vector([], 0)
                        local_t2p_l647_f7fab69391_37 = _roots.bind(_Cell(value_37))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l647_f7fab69391_37)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_36, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l642_998f1173c8_13.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l643_9b82357b6d_17.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("Map")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                with _roots.heap.scope_context:
                    try:
                        value_56 = _Vector([], 0)
                        local_t2p_l648_ad779565a6_56 = _roots.bind(_Cell(value_56))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l648_ad779565a6_56)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_55, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l644_1fb6468999_21.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("collect")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(2.0)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("(iss, side) => {\n        let keys;\n        if (iss.code === \"unrecognized_keys\" && !iss.path?.length) {\n            unrecIssue ?? (unrecIssue = iss);\n            keys = iss.keys;\n        }\n        else if (iss.code === \"invalid_key\" && iss.origin === \"record\" && iss.path?.length === 1) {\n            const k = String(iss.path[0]);\n            if (!keyIssues.has(k))\n                keyIssues.set(k, iss);\n            keys = [k];\n        }\n        else {\n            return false;\n        }\n        for (const k of keys) {\n            if (!unrecKeys.has(k))\n                unrecKeys.set(k, {});\n            unrecKeys.get(k)[side] = true;\n        }\n        return true;\n    }")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l641_85da2fe7a1_9
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l642_998f1173c8_13.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l643_9b82357b6d_17.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                def value_77(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_7055923fdf(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_78 = capture0.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture1.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture2.get()
                        value_83 = _Cell(value_82)
                        return value_77(value_79, value_81, value_83)
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_7055923fdf, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_7055923fdf), (state, capture0, capture1, capture2,))
                value_84 = _roots.keep(value_77(value_72, value_74, value_76))
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_66, value_67, value_68, value_69, value_70, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_87)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_89 = local_t2p_l639_d53044111a_4.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("issues")
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_93)
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l649_05842a0753_94 = _roots.bind(_Cell(value_94))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l649_05842a0753_94.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(0.0)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_97, value_98)
                        local_t2p_l650_18d74559bc_99 = value_99
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_101 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_103 = local_t2p_l650_18d74559bc_99
                                            value_104 = value_103 >= 0.0
                                            value_105 = value_104
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_105:
                                            break
                                        try:
                                            def value_106():
                                                nonlocal local_t2p_l650_18d74559bc_99
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_107 = local_t2p_l649_05842a0753_94.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = local_t2p_l650_18d74559bc_99
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_108, value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        local_t2p_l651_34cfb1359f_111 = value_111
                                                        _roots.scopes[-1].append(local_t2p_l651_34cfb1359f_111)
                                                    with _roots.heap.statement_context:
                                                        value_113 = local_t2p_l644_1fb6468999_21.get()
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell(value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_119 = local_t2p_l651_34cfb1359f_111
                                                                value_120 = _Cell(value_119)
                                                                value_121 = "l"
                                                                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                                                                value_123 = _Cell(value_122)
                                                                value_124 = _Vector([value_120, value_123], 2)
                                                                local_t2p_l652_5894f26a25_124 = _roots.bind(_Cell(value_124))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_126 = _roots.keep(local_t2p_l652_5894f26a25_124)
                                                            value_127 = value_126
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = _Cell("collect")
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = _Cell(True)
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_116, value_118, value_128, value_129, value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                                                        value_134 = not (value_133)
                                                        value_135 = value_134
                                                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell(value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                                                        if value_138:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_139 = local_t2p_l638_6444e06f1d_3.get()
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = _Cell(value_139)
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = _Cell("issues")
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_140, value_141)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        local_t2p_l653_07b27e793e_142 = value_142
                                                                        _roots.scopes[-1].append(local_t2p_l653_07b27e793e_142)
                                                                    with _roots.heap.statement_context:
                                                                        value_144 = local_t2p_l653_07b27e793e_142
                                                                        value_145 = _Cell(value_144)
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_146 = "push"
                                                                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                                                        _stmt_stack[-1].append(value_147)
                                                                        value_148 = _Cell(value_147)
                                                                        _stmt_stack[-1].append(value_148)
                                                                        value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_145, value_148)
                                                                        _stmt_stack[-1].append(value_149)
                                                                        local_t2p_l654_678a640f03_149 = value_149
                                                                        _roots.scopes[-1].append(local_t2p_l654_678a640f03_149)
                                                                    with _roots.heap.statement_context:
                                                                        value_151 = local_t2p_l653_07b27e793e_142
                                                                        value_152 = _Cell(value_151)
                                                                        _stmt_stack[-1].append(value_152)
                                                                        value_153 = local_t2p_l654_678a640f03_149
                                                                        value_154 = _Cell(value_153)
                                                                        _stmt_stack[-1].append(value_154)
                                                                        value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_152, value_154)
                                                                        _stmt_stack[-1].append(value_155)
                                                                        local_t2p_l655_353af15445_155 = value_155
                                                                        _roots.scopes[-1].append(local_t2p_l655_353af15445_155)
                                                                    value_157 = local_t2p_l655_353af15445_155
                                                                    value_158 = _Cell(value_157)
                                                                    _stmt_stack[-1].append(value_158)
                                                                    value_159 = local_t2p_l653_07b27e793e_142
                                                                    value_160 = _Cell(value_159)
                                                                    _stmt_stack[-1].append(value_160)
                                                                    value_161 = local_t2p_l654_678a640f03_149
                                                                    value_162 = _Cell(value_161)
                                                                    _stmt_stack[-1].append(value_162)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_163 = local_t2p_l651_34cfb1359f_111
                                                                            value_164 = _Cell(value_163)
                                                                            value_165 = _Vector([value_164], 1)
                                                                            local_t2p_l656_cd98ff9fb5_165 = _roots.bind(_Cell(value_165))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_167 = _roots.keep(local_t2p_l656_cd98ff9fb5_165)
                                                                        value_168 = value_167
                                                                    value_169 = _Cell(value_168)
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_158, value_160, value_162, value_169)
                                                                    _stmt_stack[-1].append(value_170)
                                                                    value_171 = value_170
                                                        else:
                                                            pass
                                            value_106()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_172():
                                                nonlocal local_t2p_l650_18d74559bc_99
                                                _stmt_stack.append([])
                                                try:
                                                    value_173 = local_t2p_l649_05842a0753_94.get()
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = _Cell(value_173)
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = local_t2p_l650_18d74559bc_99
                                                    value_176 = value_175 + 1.0
                                                    value_177 = _Cell(value_176)
                                                    _stmt_stack[-1].append(value_177)
                                                    value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_174, value_177)
                                                    local_t2p_l650_18d74559bc_99 = value_178
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_172()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_102:
                                if value_102.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l657_7d4f4a1a81_178 = _roots.bind(_Cell(value_102.value))
                                        with _roots.heap.statement_context:
                                            value_180 = None
                                            try:
                                                try:
                                                    def value_182():
                                                        nonlocal local_t2p_l650_18d74559bc_99
                                                        with _roots.heap.statement_context:
                                                            value_183 = local_t2p_l649_05842a0753_94.get()
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = _Cell(value_183)
                                                            _stmt_stack[-1].append(value_184)
                                                            value_185 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_184)
                                                    value_182()
                                                except _Thrown as value_181:
                                                    if value_181.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l658_63d3135f75_185 = _roots.bind(_Cell(value_181.value))
                                                    else:
                                                        raise
                                            except BaseException as value_181:
                                                value_180 = value_181
                                            if not isinstance(value_180, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_180):
                                                        pass
                                                except BaseException as value_181:
                                                    value_180 = value_181
                                            if value_180 is not None:
                                                raise value_180
                                        _stmt_stack.append([])
                                        try:
                                            value_187 = local_t2p_l657_7d4f4a1a81_178.get()
                                            _stmt_stack[-1].append(value_187)
                                            raise _Thrown("_exception_e18b50ad06c684", value_187, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_102:
                            value_101 = value_102
                        if not isinstance(value_101, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_101):
                                    _stmt_stack.append([])
                                    try:
                                        value_188 = local_t2p_l649_05842a0753_94.get()
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = _Cell(value_188)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_189)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_102:
                                value_101 = value_102
                        if value_101 is not None:
                            raise value_101
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_191 = local_t2p_l640_85f8367caa_5.get()
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell("issues")
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_192, value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_195)
                        _stmt_stack[-1].append(value_196)
                        local_t2p_l659_baca5b472a_196 = _roots.bind(_Cell(value_196))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_198 = local_t2p_l659_baca5b472a_196.get()
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(0.0)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_199, value_200)
                        local_t2p_l660_4f8a1c8e3f_201 = value_201
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_203 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_205 = local_t2p_l660_4f8a1c8e3f_201
                                            value_206 = value_205 >= 0.0
                                            value_207 = value_206
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_207:
                                            break
                                        try:
                                            def value_208():
                                                nonlocal local_t2p_l660_4f8a1c8e3f_201
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_209 = local_t2p_l659_baca5b472a_196.get()
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = _Cell(value_209)
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = local_t2p_l660_4f8a1c8e3f_201
                                                        value_212 = _Cell(value_211)
                                                        _stmt_stack[-1].append(value_212)
                                                        value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_210, value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        local_t2p_l661_e945fede9b_213 = value_213
                                                        _roots.scopes[-1].append(local_t2p_l661_e945fede9b_213)
                                                    with _roots.heap.statement_context:
                                                        value_215 = local_t2p_l644_1fb6468999_21.get()
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = _Cell(value_215)
                                                        _stmt_stack[-1].append(value_216)
                                                        value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = _Cell(value_217)
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = _Cell(value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_221 = local_t2p_l661_e945fede9b_213
                                                                value_222 = _Cell(value_221)
                                                                value_223 = "r"
                                                                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                                                value_225 = _Cell(value_224)
                                                                value_226 = _Vector([value_222, value_225], 2)
                                                                local_t2p_l662_a458eb8ed8_226 = _roots.bind(_Cell(value_226))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_228 = _roots.keep(local_t2p_l662_a458eb8ed8_226)
                                                            value_229 = value_228
                                                        value_230 = _Cell(value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = _Cell("collect")
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _Cell(True)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_218, value_220, value_230, value_231, value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = _Cell(value_233)
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_234)
                                                        value_236 = not (value_235)
                                                        value_237 = value_236
                                                        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_237,))
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = _Cell(value_238)
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_239)
                                                        if value_240:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_241 = local_t2p_l638_6444e06f1d_3.get()
                                                                        _stmt_stack[-1].append(value_241)
                                                                        value_242 = _Cell(value_241)
                                                                        _stmt_stack[-1].append(value_242)
                                                                        value_243 = _Cell("issues")
                                                                        _stmt_stack[-1].append(value_243)
                                                                        value_244 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_242, value_243)
                                                                        _stmt_stack[-1].append(value_244)
                                                                        local_t2p_l663_97fcd78a94_244 = value_244
                                                                        _roots.scopes[-1].append(local_t2p_l663_97fcd78a94_244)
                                                                    with _roots.heap.statement_context:
                                                                        value_246 = local_t2p_l663_97fcd78a94_244
                                                                        value_247 = _Cell(value_246)
                                                                        _stmt_stack[-1].append(value_247)
                                                                        value_248 = "push"
                                                                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                                                                        _stmt_stack[-1].append(value_249)
                                                                        value_250 = _Cell(value_249)
                                                                        _stmt_stack[-1].append(value_250)
                                                                        value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_247, value_250)
                                                                        _stmt_stack[-1].append(value_251)
                                                                        local_t2p_l664_0e5f0726fa_251 = value_251
                                                                        _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_251)
                                                                    with _roots.heap.statement_context:
                                                                        value_253 = local_t2p_l663_97fcd78a94_244
                                                                        value_254 = _Cell(value_253)
                                                                        _stmt_stack[-1].append(value_254)
                                                                        value_255 = local_t2p_l664_0e5f0726fa_251
                                                                        value_256 = _Cell(value_255)
                                                                        _stmt_stack[-1].append(value_256)
                                                                        value_257 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_254, value_256)
                                                                        _stmt_stack[-1].append(value_257)
                                                                        local_t2p_l665_f03452befc_257 = value_257
                                                                        _roots.scopes[-1].append(local_t2p_l665_f03452befc_257)
                                                                    value_259 = local_t2p_l665_f03452befc_257
                                                                    value_260 = _Cell(value_259)
                                                                    _stmt_stack[-1].append(value_260)
                                                                    value_261 = local_t2p_l663_97fcd78a94_244
                                                                    value_262 = _Cell(value_261)
                                                                    _stmt_stack[-1].append(value_262)
                                                                    value_263 = local_t2p_l664_0e5f0726fa_251
                                                                    value_264 = _Cell(value_263)
                                                                    _stmt_stack[-1].append(value_264)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_265 = local_t2p_l661_e945fede9b_213
                                                                            value_266 = _Cell(value_265)
                                                                            value_267 = _Vector([value_266], 1)
                                                                            local_t2p_l666_e16dd55cc3_267 = _roots.bind(_Cell(value_267))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_269 = _roots.keep(local_t2p_l666_e16dd55cc3_267)
                                                                        value_270 = value_269
                                                                    value_271 = _Cell(value_270)
                                                                    _stmt_stack[-1].append(value_271)
                                                                    value_272 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_260, value_262, value_264, value_271)
                                                                    _stmt_stack[-1].append(value_272)
                                                                    value_273 = value_272
                                                        else:
                                                            pass
                                            value_208()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_274():
                                                nonlocal local_t2p_l660_4f8a1c8e3f_201
                                                _stmt_stack.append([])
                                                try:
                                                    value_275 = local_t2p_l659_baca5b472a_196.get()
                                                    _stmt_stack[-1].append(value_275)
                                                    value_276 = _Cell(value_275)
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = local_t2p_l660_4f8a1c8e3f_201
                                                    value_278 = value_277 + 1.0
                                                    value_279 = _Cell(value_278)
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_276, value_279)
                                                    local_t2p_l660_4f8a1c8e3f_201 = value_280
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_274()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_204:
                                if value_204.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l667_78a377b956_280 = _roots.bind(_Cell(value_204.value))
                                        with _roots.heap.statement_context:
                                            value_282 = None
                                            try:
                                                try:
                                                    def value_284():
                                                        nonlocal local_t2p_l660_4f8a1c8e3f_201
                                                        with _roots.heap.statement_context:
                                                            value_285 = local_t2p_l659_baca5b472a_196.get()
                                                            _stmt_stack[-1].append(value_285)
                                                            value_286 = _Cell(value_285)
                                                            _stmt_stack[-1].append(value_286)
                                                            value_287 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_286)
                                                    value_284()
                                                except _Thrown as value_283:
                                                    if value_283.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l668_105b601752_287 = _roots.bind(_Cell(value_283.value))
                                                    else:
                                                        raise
                                            except BaseException as value_283:
                                                value_282 = value_283
                                            if not isinstance(value_282, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_282):
                                                        pass
                                                except BaseException as value_283:
                                                    value_282 = value_283
                                            if value_282 is not None:
                                                raise value_282
                                        _stmt_stack.append([])
                                        try:
                                            value_289 = local_t2p_l667_78a377b956_280.get()
                                            _stmt_stack[-1].append(value_289)
                                            raise _Thrown("_exception_e18b50ad06c684", value_289, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_204:
                            value_203 = value_204
                        if not isinstance(value_203, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_203):
                                    _stmt_stack.append([])
                                    try:
                                        value_290 = local_t2p_l659_baca5b472a_196.get()
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = _Cell(value_290)
                                        _stmt_stack[-1].append(value_291)
                                        value_292 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_291)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_204:
                                value_203 = value_204
                        if value_203 is not None:
                            raise value_203
            _stmt_stack.append([])
            try:
                value_293 = local_t2p_l645_e74e9d1d11_25
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_295 = _Vector([], 0)
                                        local_t2p_l669_b5eb9cb06d_295 = _roots.bind(_Cell(value_295))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_297 = _roots.keep(local_t2p_l669_b5eb9cb06d_295)
                                        value_298 = _Cell(value_297)
                                        _stmt_stack[-1].append(value_298)
                                        value_299 = local_t2p_l641_85da2fe7a1_9
                                        value_300 = _Cell(value_299)
                                        _stmt_stack[-1].append(value_300)
                                        value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300)
                                        _stmt_stack[-1].append(value_301)
                                        value_302 = _Cell(value_301)
                                        _stmt_stack[-1].append(value_302)
                                        value_303 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_298, value_302)
                                    value_304 = _roots.keep(local_t2p_l669_b5eb9cb06d_295)
                                    value_305 = value_304
                                value_306 = _Cell(value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_306)
                                _stmt_stack[-1].append(value_307)
                                local_t2p_l670_82db0306ec_307 = value_307
                                _roots.scopes[-1].append(local_t2p_l670_82db0306ec_307)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_309 = local_t2p_l670_82db0306ec_307
                                value_310 = _Cell(value_309)
                                _stmt_stack[-1].append(value_310)
                                value_311 = "filter"
                                value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                                _stmt_stack[-1].append(value_312)
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                value_314 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_310, value_313)
                                _stmt_stack[-1].append(value_314)
                                local_t2p_l671_de96e09137_314 = value_314
                                _roots.scopes[-1].append(local_t2p_l671_de96e09137_314)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_316 = local_t2p_l670_82db0306ec_307
                                value_317 = _Cell(value_316)
                                _stmt_stack[-1].append(value_317)
                                value_318 = local_t2p_l671_de96e09137_314
                                value_319 = _Cell(value_318)
                                _stmt_stack[-1].append(value_319)
                                value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_317, value_319)
                                _stmt_stack[-1].append(value_320)
                                local_t2p_l672_cebd02ed0f_320 = value_320
                                _roots.scopes[-1].append(local_t2p_l672_cebd02ed0f_320)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_322 = local_t2p_l672_cebd02ed0f_320
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            value_324 = local_t2p_l670_82db0306ec_307
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = local_t2p_l671_de96e09137_314
                            value_327 = _Cell(value_326)
                            _stmt_stack[-1].append(value_327)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_328 = _Cell("")
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell("([, f]) => f.l && f.r")
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = _Cell(False)
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _Cell(True)
                                    _stmt_stack[-1].append(value_332)
                                    def value_333():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_5bc85cb4a3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_333()
                                        return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_5bc85cb4a3, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_5bc85cb4a3), (state, ))
                                    value_334 = _roots.keep(value_333())
                                    value_335 = _Cell(value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_328, value_329, value_330, value_331, value_332, value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = _roots.keep(_Vector([value_337], 1))
                                    local_t2p_l673_c96414d41c_338 = _roots.bind(_Cell(value_338))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_340 = _roots.keep(local_t2p_l673_c96414d41c_338)
                                value_341 = value_340
                            value_342 = _Cell(value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_323, value_325, value_327, value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = value_343
                        local_t2p_l674_d1ce2788bf_344 = value_344
                        _roots.scopes[-1].append(local_t2p_l674_d1ce2788bf_344)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_346 = local_t2p_l674_d1ce2788bf_344
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = "map"
                        value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_348,))
                        _stmt_stack[-1].append(value_349)
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_347, value_350)
                        _stmt_stack[-1].append(value_351)
                        local_t2p_l675_4094721b58_351 = value_351
                        _roots.scopes[-1].append(local_t2p_l675_4094721b58_351)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_353 = local_t2p_l674_d1ce2788bf_344
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = local_t2p_l675_4094721b58_351
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_354, value_356)
                        _stmt_stack[-1].append(value_357)
                        local_t2p_l676_0cbaeab165_357 = value_357
                        _roots.scopes[-1].append(local_t2p_l676_0cbaeab165_357)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_359 = local_t2p_l676_0cbaeab165_357
                    value_360 = _Cell(value_359)
                    _stmt_stack[-1].append(value_360)
                    value_361 = local_t2p_l674_d1ce2788bf_344
                    value_362 = _Cell(value_361)
                    _stmt_stack[-1].append(value_362)
                    value_363 = local_t2p_l675_4094721b58_351
                    value_364 = _Cell(value_363)
                    _stmt_stack[-1].append(value_364)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_365 = _Cell("")
                            _stmt_stack[-1].append(value_365)
                            value_366 = _Cell(1.0)
                            _stmt_stack[-1].append(value_366)
                            value_367 = _Cell("([k]) => k")
                            _stmt_stack[-1].append(value_367)
                            value_368 = _Cell(False)
                            _stmt_stack[-1].append(value_368)
                            value_369 = _Cell(True)
                            _stmt_stack[-1].append(value_369)
                            def value_370():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_6ad3e1c6e7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_370()
                                return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_6ad3e1c6e7, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_6ad3e1c6e7), (state, ))
                            value_371 = _roots.keep(value_370())
                            value_372 = _Cell(value_371)
                            _stmt_stack[-1].append(value_372)
                            value_373 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_365, value_366, value_367, value_368, value_369, value_372)
                            _stmt_stack[-1].append(value_373)
                            value_374 = _Cell(value_373)
                            _stmt_stack[-1].append(value_374)
                            value_375 = _roots.keep(_Vector([value_374], 1))
                            local_t2p_l677_94601467aa_375 = _roots.bind(_Cell(value_375))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_377 = _roots.keep(local_t2p_l677_94601467aa_375)
                        value_378 = value_377
                    value_379 = _Cell(value_378)
                    _stmt_stack[-1].append(value_379)
                    value_380 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_360, value_362, value_364, value_379)
                    _stmt_stack[-1].append(value_380)
                    value_381 = value_380
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_294, value_382)
            except (_Return, _Thrown) as _stmt_error:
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
                value_384 = local_t2p_l645_e74e9d1d11_25
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell(value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell("length")
                _stmt_stack[-1].append(value_388)
                value_389 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_387, value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_390)
                if value_391:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_392 = _Cell("aggregated")
                            _stmt_stack[-1].append(value_392)
                            value_393 = _Cell(False)
                            _stmt_stack[-1].append(value_393)
                            value_394 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_392, value_393)
                            _stmt_stack[-1].append(value_394)
                            local_t2p_l678_6c87c6a3ff_394 = _roots.bind(_Cell(value_394))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_396 = local_t2p_l678_6c87c6a3ff_394.get()
                            _stmt_stack[-1].append(value_396)
                            value_397 = _Cell(value_396)
                            _stmt_stack[-1].append(value_397)
                            value_398 = local_t2p_l642_998f1173c8_13.get()
                            _stmt_stack[-1].append(value_398)
                            value_399 = _Cell(value_398)
                            _stmt_stack[-1].append(value_399)
                            value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399)
                            _stmt_stack[-1].append(value_400)
                            value_401 = _Cell(value_400)
                            _stmt_stack[-1].append(value_401)
                            value_402 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_401)
                            if value_402:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_404 = local_t2p_l645_e74e9d1d11_25
                                        value_405 = _Cell(value_404)
                                        _stmt_stack[-1].append(value_405)
                                        value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405)
                                        _stmt_stack[-1].append(value_406)
                                        local_t2p_l679_59386d15de_406 = value_406
                                        _roots.scopes[-1].append(local_t2p_l679_59386d15de_406)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_408 = local_t2p_l679_59386d15de_406
                                        value_409 = _Cell(value_408)
                                        _stmt_stack[-1].append(value_409)
                                        value_410 = "filter"
                                        value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_410,))
                                        _stmt_stack[-1].append(value_411)
                                        value_412 = _Cell(value_411)
                                        _stmt_stack[-1].append(value_412)
                                        value_413 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_409, value_412)
                                        _stmt_stack[-1].append(value_413)
                                        local_t2p_l680_60d4bff0cf_413 = value_413
                                        _roots.scopes[-1].append(local_t2p_l680_60d4bff0cf_413)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_415 = local_t2p_l679_59386d15de_406
                                        value_416 = _Cell(value_415)
                                        _stmt_stack[-1].append(value_416)
                                        value_417 = local_t2p_l680_60d4bff0cf_413
                                        value_418 = _Cell(value_417)
                                        _stmt_stack[-1].append(value_418)
                                        value_419 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_416, value_418)
                                        _stmt_stack[-1].append(value_419)
                                        local_t2p_l681_68a5fc9c41_419 = value_419
                                        _roots.scopes[-1].append(local_t2p_l681_68a5fc9c41_419)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_421 = local_t2p_l681_68a5fc9c41_419
                                    value_422 = _Cell(value_421)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = local_t2p_l679_59386d15de_406
                                    value_424 = _Cell(value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = local_t2p_l680_60d4bff0cf_413
                                    value_426 = _Cell(value_425)
                                    _stmt_stack[-1].append(value_426)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_427 = _Cell("")
                                            _stmt_stack[-1].append(value_427)
                                            value_428 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = _Cell("(k) => unrecIssue.keys.includes(k)")
                                            _stmt_stack[-1].append(value_429)
                                            value_430 = _Cell(False)
                                            _stmt_stack[-1].append(value_430)
                                            value_431 = _Cell(True)
                                            _stmt_stack[-1].append(value_431)
                                            value_432 = local_t2p_l642_998f1173c8_13.get()
                                            _stmt_stack[-1].append(value_432)
                                            value_433 = _Cell(value_432)
                                            _stmt_stack[-1].append(value_433)
                                            def value_434(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_435 = capture0.get()
                                                    value_436 = _Cell(value_435)
                                                    return value_434(value_436)
                                                return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb), (state, capture0,))
                                            value_437 = _roots.keep(value_434(value_433))
                                            value_438 = _Cell(value_437)
                                            _stmt_stack[-1].append(value_438)
                                            value_439 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_427, value_428, value_429, value_430, value_431, value_438)
                                            _stmt_stack[-1].append(value_439)
                                            value_440 = _Cell(value_439)
                                            _stmt_stack[-1].append(value_440)
                                            value_441 = _roots.keep(_Vector([value_440], 1))
                                            local_t2p_l682_ba80ab6d2f_441 = _roots.bind(_Cell(value_441))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_443 = _roots.keep(local_t2p_l682_ba80ab6d2f_441)
                                        value_444 = value_443
                                    value_445 = _Cell(value_444)
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_422, value_424, value_426, value_445)
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = value_446
                                value_403 = value_447
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_448 = _Vector([], 0)
                                        local_t2p_l683_80b808841d_448 = _roots.bind(_Cell(value_448))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_450 = _roots.keep(local_t2p_l683_80b808841d_448)
                                    value_451 = value_450
                                value_452 = _Cell(value_451)
                                _stmt_stack[-1].append(value_452)
                                value_453 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_452)
                                _stmt_stack[-1].append(value_453)
                                value_403 = value_453
                            value_454 = _Cell(value_403)
                            _stmt_stack[-1].append(value_454)
                            value_455 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_397, value_454)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_456 = local_t2p_l678_6c87c6a3ff_394.get()
                            _stmt_stack[-1].append(value_456)
                            value_457 = _Cell(value_456)
                            _stmt_stack[-1].append(value_457)
                            value_458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_457)
                            _stmt_stack[-1].append(value_458)
                            value_459 = _Cell(value_458)
                            _stmt_stack[-1].append(value_459)
                            value_460 = _Cell("length")
                            _stmt_stack[-1].append(value_460)
                            value_461 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_459, value_460)
                            _stmt_stack[-1].append(value_461)
                            value_462 = _Cell(value_461)
                            _stmt_stack[-1].append(value_462)
                            value_463 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_462)
                            if value_463:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_464 = local_t2p_l638_6444e06f1d_3.get()
                                            _stmt_stack[-1].append(value_464)
                                            value_465 = _Cell(value_464)
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = _Cell("issues")
                                            _stmt_stack[-1].append(value_466)
                                            value_467 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_465, value_466)
                                            _stmt_stack[-1].append(value_467)
                                            local_t2p_l684_6b13b4dad6_467 = value_467
                                            _roots.scopes[-1].append(local_t2p_l684_6b13b4dad6_467)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_469 = local_t2p_l684_6b13b4dad6_467
                                            value_470 = _Cell(value_469)
                                            _stmt_stack[-1].append(value_470)
                                            value_471 = "push"
                                            value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_471,))
                                            _stmt_stack[-1].append(value_472)
                                            value_473 = _Cell(value_472)
                                            _stmt_stack[-1].append(value_473)
                                            value_474 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_470, value_473)
                                            _stmt_stack[-1].append(value_474)
                                            local_t2p_l685_bed57af6b0_474 = value_474
                                            _roots.scopes[-1].append(local_t2p_l685_bed57af6b0_474)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_476 = local_t2p_l684_6b13b4dad6_467
                                            value_477 = _Cell(value_476)
                                            _stmt_stack[-1].append(value_477)
                                            value_478 = local_t2p_l685_bed57af6b0_474
                                            value_479 = _Cell(value_478)
                                            _stmt_stack[-1].append(value_479)
                                            value_480 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_477, value_479)
                                            _stmt_stack[-1].append(value_480)
                                            local_t2p_l686_92366ffb5a_480 = value_480
                                            _roots.scopes[-1].append(local_t2p_l686_92366ffb5a_480)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_482 = local_t2p_l686_92366ffb5a_480
                                        value_483 = _Cell(value_482)
                                        _stmt_stack[-1].append(value_483)
                                        value_484 = local_t2p_l684_6b13b4dad6_467
                                        value_485 = _Cell(value_484)
                                        _stmt_stack[-1].append(value_485)
                                        value_486 = local_t2p_l685_bed57af6b0_474
                                        value_487 = _Cell(value_486)
                                        _stmt_stack[-1].append(value_487)
                                        def value_488():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_489 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                            _stmt_stack[-1].append(value_489)
                                                            local_t2p_l687_bc56bf406b_489 = value_489
                                                            _roots.scopes[-1].append(local_t2p_l687_bc56bf406b_489)
                                                        with _roots.heap.statement_context:
                                                            value_491 = local_t2p_l687_bc56bf406b_489
                                                            value_492 = _Cell(value_491)
                                                            _stmt_stack[-1].append(value_492)
                                                            value_493 = local_t2p_l642_998f1173c8_13.get()
                                                            _stmt_stack[-1].append(value_493)
                                                            value_494 = _Cell(value_493)
                                                            _stmt_stack[-1].append(value_494)
                                                            value_495 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_494)
                                                            _stmt_stack[-1].append(value_495)
                                                            value_496 = _Cell(value_495)
                                                            _stmt_stack[-1].append(value_496)
                                                            value_497 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_492, value_496)
                                                        with _roots.heap.statement_context:
                                                            value_498 = local_t2p_l687_bc56bf406b_489
                                                            value_499 = _Cell(value_498)
                                                            _stmt_stack[-1].append(value_499)
                                                            value_500 = _Cell("keys")
                                                            _stmt_stack[-1].append(value_500)
                                                            value_501 = local_t2p_l678_6c87c6a3ff_394.get()
                                                            _stmt_stack[-1].append(value_501)
                                                            value_502 = _Cell(value_501)
                                                            _stmt_stack[-1].append(value_502)
                                                            value_503 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_502)
                                                            _stmt_stack[-1].append(value_503)
                                                            value_504 = _Cell(value_503)
                                                            _stmt_stack[-1].append(value_504)
                                                            value_505 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_499, value_500, value_504)
                                                        value_506 = local_t2p_l687_bc56bf406b_489
                                                        value_507 = value_506
                                                    value_508 = _Cell(value_507)
                                                    _stmt_stack[-1].append(value_508)
                                                    value_509 = _roots.keep(_Vector([value_508], 1))
                                                    local_t2p_l688_493fa9e565_509 = _roots.bind(_Cell(value_509))
                                                value_511 = _roots.keep(local_t2p_l688_493fa9e565_509)
                                                value_512 = value_511
                                            return value_512
                                        value_513 = _roots.keep(value_488())
                                        value_514 = _Cell(value_513)
                                        _stmt_stack[-1].append(value_514)
                                        value_515 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_483, value_485, value_487, value_514)
                                        _stmt_stack[-1].append(value_515)
                                        value_516 = value_515
                            else:
                                pass
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_517 = local_t2p_l645_e74e9d1d11_25
                                    value_518 = _Cell(value_517)
                                    _stmt_stack[-1].append(value_518)
                                    value_519 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_518)
                                    _stmt_stack[-1].append(value_519)
                                    value_520 = _Cell(value_519)
                                    _stmt_stack[-1].append(value_520)
                                    value_521 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_520)
                                    _stmt_stack[-1].append(value_521)
                                    local_t2p_l689_b1b645e8d3_521 = _roots.bind(_Cell(value_521))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_523 = local_t2p_l689_b1b645e8d3_521.get()
                                    _stmt_stack[-1].append(value_523)
                                    value_524 = _Cell(value_523)
                                    _stmt_stack[-1].append(value_524)
                                    value_525 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_525)
                                    value_526 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_524, value_525)
                                    local_t2p_l690_e5fb00f723_526 = value_526
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_528 = None
                                    try:
                                        try:
                                            def value_530():
                                                nonlocal local_t2p_l690_e5fb00f723_526
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_531 = local_t2p_l690_e5fb00f723_526
                                                            value_532 = value_531 >= 0.0
                                                            value_533 = value_532
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_533:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_534 = local_t2p_l689_b1b645e8d3_521.get()
                                                                    _stmt_stack[-1].append(value_534)
                                                                    value_535 = _Cell(value_534)
                                                                    _stmt_stack[-1].append(value_535)
                                                                    value_536 = local_t2p_l690_e5fb00f723_526
                                                                    value_537 = _Cell(value_536)
                                                                    _stmt_stack[-1].append(value_537)
                                                                    value_538 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_535, value_537)
                                                                    _stmt_stack[-1].append(value_538)
                                                                    local_t2p_l691_23161ab220_538 = _roots.bind(_Cell(value_538))
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_540 = local_t2p_l678_6c87c6a3ff_394.get()
                                                                                    _stmt_stack[-1].append(value_540)
                                                                                    value_541 = _Cell(value_540)
                                                                                    _stmt_stack[-1].append(value_541)
                                                                                    value_542 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_541)
                                                                                    _stmt_stack[-1].append(value_542)
                                                                                    local_t2p_l692_134db50d7d_542 = value_542
                                                                                    _roots.scopes[-1].append(local_t2p_l692_134db50d7d_542)
                                                                                with _roots.heap.statement_context:
                                                                                    value_544 = local_t2p_l692_134db50d7d_542
                                                                                    value_545 = _Cell(value_544)
                                                                                    _stmt_stack[-1].append(value_545)
                                                                                    value_546 = "includes"
                                                                                    value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_546,))
                                                                                    _stmt_stack[-1].append(value_547)
                                                                                    value_548 = _Cell(value_547)
                                                                                    _stmt_stack[-1].append(value_548)
                                                                                    value_549 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_545, value_548)
                                                                                    _stmt_stack[-1].append(value_549)
                                                                                    local_t2p_l693_291882e2f9_549 = value_549
                                                                                    _roots.scopes[-1].append(local_t2p_l693_291882e2f9_549)
                                                                                with _roots.heap.statement_context:
                                                                                    value_551 = local_t2p_l692_134db50d7d_542
                                                                                    value_552 = _Cell(value_551)
                                                                                    _stmt_stack[-1].append(value_552)
                                                                                    value_553 = local_t2p_l693_291882e2f9_549
                                                                                    value_554 = _Cell(value_553)
                                                                                    _stmt_stack[-1].append(value_554)
                                                                                    value_555 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_552, value_554)
                                                                                    _stmt_stack[-1].append(value_555)
                                                                                    local_t2p_l694_4663863b8a_555 = value_555
                                                                                    _roots.scopes[-1].append(local_t2p_l694_4663863b8a_555)
                                                                                value_557 = local_t2p_l694_4663863b8a_555
                                                                                value_558 = _Cell(value_557)
                                                                                _stmt_stack[-1].append(value_558)
                                                                                value_559 = local_t2p_l692_134db50d7d_542
                                                                                value_560 = _Cell(value_559)
                                                                                _stmt_stack[-1].append(value_560)
                                                                                value_561 = local_t2p_l693_291882e2f9_549
                                                                                value_562 = _Cell(value_561)
                                                                                _stmt_stack[-1].append(value_562)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_563 = local_t2p_l691_23161ab220_538.get()
                                                                                        value_564 = _Cell(value_563)
                                                                                        value_565 = _Vector([value_564], 1)
                                                                                        local_t2p_l695_c036deef79_565 = _roots.bind(_Cell(value_565))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_567 = _roots.keep(local_t2p_l695_c036deef79_565)
                                                                                    value_568 = value_567
                                                                                value_569 = _Cell(value_568)
                                                                                _stmt_stack[-1].append(value_569)
                                                                                value_570 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_558, value_560, value_562, value_569)
                                                                                _stmt_stack[-1].append(value_570)
                                                                                value_571 = value_570
                                                                            value_572 = _Cell(value_571)
                                                                            _stmt_stack[-1].append(value_572)
                                                                            value_573 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_572)
                                                                            value_574 = not (value_573)
                                                                            value_575 = value_574
                                                                            value_576 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_575,))
                                                                            _stmt_stack[-1].append(value_576)
                                                                            local_t2p_l696_cdc11a75b6_576 = value_576
                                                                            _roots.scopes[-1].append(local_t2p_l696_cdc11a75b6_576)
                                                                        value_578 = local_t2p_l696_cdc11a75b6_576
                                                                        value_579 = _Cell(value_578)
                                                                        _stmt_stack[-1].append(value_579)
                                                                        value_580 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_579)
                                                                        if value_580:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_582 = local_t2p_l643_9b82357b6d_17.get()
                                                                                    _stmt_stack[-1].append(value_582)
                                                                                    value_583 = _Cell(value_582)
                                                                                    _stmt_stack[-1].append(value_583)
                                                                                    value_584 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_583)
                                                                                    _stmt_stack[-1].append(value_584)
                                                                                    local_t2p_l697_7c5a81d2ed_584 = value_584
                                                                                    _roots.scopes[-1].append(local_t2p_l697_7c5a81d2ed_584)
                                                                                with _roots.heap.statement_context:
                                                                                    value_586 = local_t2p_l697_7c5a81d2ed_584
                                                                                    value_587 = _Cell(value_586)
                                                                                    _stmt_stack[-1].append(value_587)
                                                                                    value_588 = "has"
                                                                                    value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_588,))
                                                                                    _stmt_stack[-1].append(value_589)
                                                                                    value_590 = _Cell(value_589)
                                                                                    _stmt_stack[-1].append(value_590)
                                                                                    value_591 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_587, value_590)
                                                                                    _stmt_stack[-1].append(value_591)
                                                                                    local_t2p_l698_842daee19c_591 = value_591
                                                                                    _roots.scopes[-1].append(local_t2p_l698_842daee19c_591)
                                                                                with _roots.heap.statement_context:
                                                                                    value_593 = local_t2p_l697_7c5a81d2ed_584
                                                                                    value_594 = _Cell(value_593)
                                                                                    _stmt_stack[-1].append(value_594)
                                                                                    value_595 = local_t2p_l698_842daee19c_591
                                                                                    value_596 = _Cell(value_595)
                                                                                    _stmt_stack[-1].append(value_596)
                                                                                    value_597 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_594, value_596)
                                                                                    _stmt_stack[-1].append(value_597)
                                                                                    local_t2p_l699_7be156771c_597 = value_597
                                                                                    _roots.scopes[-1].append(local_t2p_l699_7be156771c_597)
                                                                                value_599 = local_t2p_l699_7be156771c_597
                                                                                value_600 = _Cell(value_599)
                                                                                _stmt_stack[-1].append(value_600)
                                                                                value_601 = local_t2p_l697_7c5a81d2ed_584
                                                                                value_602 = _Cell(value_601)
                                                                                _stmt_stack[-1].append(value_602)
                                                                                value_603 = local_t2p_l698_842daee19c_591
                                                                                value_604 = _Cell(value_603)
                                                                                _stmt_stack[-1].append(value_604)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_605 = local_t2p_l691_23161ab220_538.get()
                                                                                        value_606 = _Cell(value_605)
                                                                                        value_607 = _Vector([value_606], 1)
                                                                                        local_t2p_l700_7aaa304b72_607 = _roots.bind(_Cell(value_607))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_609 = _roots.keep(local_t2p_l700_7aaa304b72_607)
                                                                                    value_610 = value_609
                                                                                value_611 = _Cell(value_610)
                                                                                _stmt_stack[-1].append(value_611)
                                                                                value_612 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_600, value_602, value_604, value_611)
                                                                                _stmt_stack[-1].append(value_612)
                                                                                value_613 = value_612
                                                                            value_581 = value_613
                                                                        else:
                                                                            value_614 = local_t2p_l696_cdc11a75b6_576
                                                                            value_581 = value_614
                                                                        value_615 = _roots.keep(value_581)
                                                                    value_616 = _Cell(value_615)
                                                                    _stmt_stack[-1].append(value_616)
                                                                    value_617 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_616)
                                                                    if value_617:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_618 = local_t2p_l638_6444e06f1d_3.get()
                                                                                    _stmt_stack[-1].append(value_618)
                                                                                    value_619 = _Cell(value_618)
                                                                                    _stmt_stack[-1].append(value_619)
                                                                                    value_620 = _Cell("issues")
                                                                                    _stmt_stack[-1].append(value_620)
                                                                                    value_621 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_619, value_620)
                                                                                    _stmt_stack[-1].append(value_621)
                                                                                    local_t2p_l701_5f794eb7c4_621 = value_621
                                                                                    _roots.scopes[-1].append(local_t2p_l701_5f794eb7c4_621)
                                                                                with _roots.heap.statement_context:
                                                                                    value_623 = local_t2p_l701_5f794eb7c4_621
                                                                                    value_624 = _Cell(value_623)
                                                                                    _stmt_stack[-1].append(value_624)
                                                                                    value_625 = "push"
                                                                                    value_626 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_625,))
                                                                                    _stmt_stack[-1].append(value_626)
                                                                                    value_627 = _Cell(value_626)
                                                                                    _stmt_stack[-1].append(value_627)
                                                                                    value_628 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_624, value_627)
                                                                                    _stmt_stack[-1].append(value_628)
                                                                                    local_t2p_l702_aeca9e656a_628 = value_628
                                                                                    _roots.scopes[-1].append(local_t2p_l702_aeca9e656a_628)
                                                                                with _roots.heap.statement_context:
                                                                                    value_630 = local_t2p_l701_5f794eb7c4_621
                                                                                    value_631 = _Cell(value_630)
                                                                                    _stmt_stack[-1].append(value_631)
                                                                                    value_632 = local_t2p_l702_aeca9e656a_628
                                                                                    value_633 = _Cell(value_632)
                                                                                    _stmt_stack[-1].append(value_633)
                                                                                    value_634 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_631, value_633)
                                                                                    _stmt_stack[-1].append(value_634)
                                                                                    local_t2p_l703_80f3c30de0_634 = value_634
                                                                                    _roots.scopes[-1].append(local_t2p_l703_80f3c30de0_634)
                                                                                value_636 = local_t2p_l703_80f3c30de0_634
                                                                                value_637 = _Cell(value_636)
                                                                                _stmt_stack[-1].append(value_637)
                                                                                value_638 = local_t2p_l701_5f794eb7c4_621
                                                                                value_639 = _Cell(value_638)
                                                                                _stmt_stack[-1].append(value_639)
                                                                                value_640 = local_t2p_l702_aeca9e656a_628
                                                                                value_641 = _Cell(value_640)
                                                                                _stmt_stack[-1].append(value_641)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_642():
                                                                                            nonlocal local_t2p_l690_e5fb00f723_526
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_643 = local_t2p_l643_9b82357b6d_17.get()
                                                                                                    _stmt_stack[-1].append(value_643)
                                                                                                    value_644 = _Cell(value_643)
                                                                                                    _stmt_stack[-1].append(value_644)
                                                                                                    value_645 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_644)
                                                                                                    _stmt_stack[-1].append(value_645)
                                                                                                    local_t2p_l704_98633b8250_645 = value_645
                                                                                                    _roots.scopes[-1].append(local_t2p_l704_98633b8250_645)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_647 = local_t2p_l704_98633b8250_645
                                                                                                    value_648 = _Cell(value_647)
                                                                                                    _stmt_stack[-1].append(value_648)
                                                                                                    value_649 = "get"
                                                                                                    value_650 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_649,))
                                                                                                    _stmt_stack[-1].append(value_650)
                                                                                                    value_651 = _Cell(value_650)
                                                                                                    _stmt_stack[-1].append(value_651)
                                                                                                    value_652 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_648, value_651)
                                                                                                    _stmt_stack[-1].append(value_652)
                                                                                                    local_t2p_l705_e7f5534963_652 = value_652
                                                                                                    _roots.scopes[-1].append(local_t2p_l705_e7f5534963_652)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_654 = local_t2p_l704_98633b8250_645
                                                                                                    value_655 = _Cell(value_654)
                                                                                                    _stmt_stack[-1].append(value_655)
                                                                                                    value_656 = local_t2p_l705_e7f5534963_652
                                                                                                    value_657 = _Cell(value_656)
                                                                                                    _stmt_stack[-1].append(value_657)
                                                                                                    value_658 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_655, value_657)
                                                                                                    _stmt_stack[-1].append(value_658)
                                                                                                    local_t2p_l706_09657225a7_658 = value_658
                                                                                                    _roots.scopes[-1].append(local_t2p_l706_09657225a7_658)
                                                                                                value_660 = local_t2p_l706_09657225a7_658
                                                                                                value_661 = _Cell(value_660)
                                                                                                _stmt_stack[-1].append(value_661)
                                                                                                value_662 = local_t2p_l704_98633b8250_645
                                                                                                value_663 = _Cell(value_662)
                                                                                                _stmt_stack[-1].append(value_663)
                                                                                                value_664 = local_t2p_l705_e7f5534963_652
                                                                                                value_665 = _Cell(value_664)
                                                                                                _stmt_stack[-1].append(value_665)
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_666 = local_t2p_l691_23161ab220_538.get()
                                                                                                        value_667 = _Cell(value_666)
                                                                                                        value_668 = _Vector([value_667], 1)
                                                                                                        local_t2p_l707_808941561b_668 = _roots.bind(_Cell(value_668))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_670 = _roots.keep(local_t2p_l707_808941561b_668)
                                                                                                    value_671 = value_670
                                                                                                value_672 = _Cell(value_671)
                                                                                                _stmt_stack[-1].append(value_672)
                                                                                                value_673 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_661, value_663, value_665, value_672)
                                                                                                _stmt_stack[-1].append(value_673)
                                                                                                value_674 = value_673
                                                                                            return value_674
                                                                                        value_675 = _roots.keep(value_642())
                                                                                        value_676 = _Cell(value_675)
                                                                                        _stmt_stack[-1].append(value_676)
                                                                                        value_677 = _roots.keep(_Vector([value_676], 1))
                                                                                        local_t2p_l708_5e30f2c0b4_677 = _roots.bind(_Cell(value_677))
                                                                                    value_679 = _roots.keep(local_t2p_l708_5e30f2c0b4_677)
                                                                                    value_680 = value_679
                                                                                value_681 = _Cell(value_680)
                                                                                _stmt_stack[-1].append(value_681)
                                                                                value_682 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_637, value_639, value_641, value_681)
                                                                                _stmt_stack[-1].append(value_682)
                                                                                value_683 = value_682
                                                                    else:
                                                                        pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_684 = local_t2p_l689_b1b645e8d3_521.get()
                                                                _stmt_stack[-1].append(value_684)
                                                                value_685 = _Cell(value_684)
                                                                _stmt_stack[-1].append(value_685)
                                                                value_686 = local_t2p_l690_e5fb00f723_526
                                                                value_687 = value_686 + 1.0
                                                                value_688 = _Cell(value_687)
                                                                _stmt_stack[-1].append(value_688)
                                                                value_689 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_685, value_688)
                                                                local_t2p_l690_e5fb00f723_526 = value_689
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_530()
                                        except _Thrown as value_529:
                                            if value_529.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l709_b1faa52625_689 = _roots.bind(_Cell(value_529.value))
                                                    with _roots.heap.statement_context:
                                                        value_691 = None
                                                        try:
                                                            try:
                                                                def value_693():
                                                                    nonlocal local_t2p_l690_e5fb00f723_526
                                                                    with _roots.heap.statement_context:
                                                                        value_694 = local_t2p_l689_b1b645e8d3_521.get()
                                                                        _stmt_stack[-1].append(value_694)
                                                                        value_695 = _Cell(value_694)
                                                                        _stmt_stack[-1].append(value_695)
                                                                        value_696 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_695)
                                                                value_693()
                                                            except _Thrown as value_692:
                                                                if value_692.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l710_4392852b6a_696 = _roots.bind(_Cell(value_692.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_692:
                                                            value_691 = value_692
                                                        if not isinstance(value_691, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_691):
                                                                    pass
                                                            except BaseException as value_692:
                                                                value_691 = value_692
                                                        if value_691 is not None:
                                                            raise value_691
                                                    with _roots.heap.statement_context:
                                                        value_698 = local_t2p_l709_b1faa52625_689.get()
                                                        _stmt_stack[-1].append(value_698)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_698, True)
                                            else:
                                                raise
                                    except BaseException as value_529:
                                        value_528 = value_529
                                    if not isinstance(value_528, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_528):
                                                def value_699():
                                                    nonlocal local_t2p_l690_e5fb00f723_526
                                                    with _roots.heap.statement_context:
                                                        value_700 = local_t2p_l689_b1b645e8d3_521.get()
                                                        _stmt_stack[-1].append(value_700)
                                                        value_701 = _Cell(value_700)
                                                        _stmt_stack[-1].append(value_701)
                                                        value_702 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_701)
                                                value_699()
                                        except BaseException as value_529:
                                            value_528 = value_529
                                    if value_528 is not None:
                                        raise value_528
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_703 = local_t2p_l646_9f9576e58c_29
                value_704 = _Cell(value_703)
                _stmt_stack[-1].append(value_704)
                value_705 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:57106")
                _stmt_stack[-1].append(value_705)
                value_706 = _Cell("mergeValues")
                _stmt_stack[-1].append(value_706)
                value_707 = _Cell(2.0)
                _stmt_stack[-1].append(value_707)
                value_708 = _Cell("function mergeValues(a, b) {\n    // const aType = parse.t(a);\n    // const bType = parse.t(b);\n    if (a === b) {\n        return { valid: true, data: a };\n    }\n    if (a instanceof Date && b instanceof Date && +a === +b) {\n        return { valid: true, data: a };\n    }\n    if (util.isPlainObject(a) && util.isPlainObject(b)) {\n        const bKeys = Object.keys(b);\n        const sharedKeys = Object.keys(a).filter((key) => bKeys.indexOf(key) !== -1);\n        const newObj = { ...a, ...b };\n        if (Object.prototype.hasOwnProperty.call(newObj, \"__proto__\"))\n            delete newObj.__proto__;\n        for (const key of sharedKeys) {\n            if (key === \"__proto__\")\n                continue;\n            const sharedValue = mergeValues(a[key], b[key]);\n            if (!sharedValue.valid) {\n                return {\n                    valid: false,\n                    mergeErrorPath: [key, ...sharedValue.mergeErrorPath],\n                };\n            }\n            newObj[key] = sharedValue.data;\n        }\n        return { valid: true, data: newObj };\n    }\n    if (Array.isArray(a) && Array.isArray(b)) {\n        if (a.length !== b.length) {\n            return { valid: false, mergeErrorPath: [] };\n        }\n        const newArray = [];\n        for (let index = 0; index < a.length; index++) {\n            const itemA = a[index];\n            const itemB = b[index];\n            const sharedValue = mergeValues(itemA, itemB);\n            if (!sharedValue.valid) {\n                return {\n                    valid: false,\n                    mergeErrorPath: [index, ...sharedValue.mergeErrorPath],\n                };\n            }\n            newArray.push(sharedValue.data);\n        }\n        return { valid: true, data: newArray };\n    }\n    return { valid: false, mergeErrorPath: [] };\n}")
                _stmt_stack[-1].append(value_708)
                value_709 = _Cell(True)
                _stmt_stack[-1].append(value_709)
                value_710 = _Cell(True)
                _stmt_stack[-1].append(value_710)
                def value_711():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_711()
                    return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b), (state, ))
                value_712 = _roots.keep(value_711())
                value_713 = _Cell(value_712)
                _stmt_stack[-1].append(value_713)
                value_714 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_705, value_706, value_707, value_708, value_709, value_710, value_713)
                _stmt_stack[-1].append(value_714)
                value_715 = _Cell(value_714)
                _stmt_stack[-1].append(value_715)
                value_716 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_716)
                value_717 = _Cell(value_716)
                _stmt_stack[-1].append(value_717)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_718 = local_t2p_l639_d53044111a_4.get()
                        _stmt_stack[-1].append(value_718)
                        value_719 = _Cell(value_718)
                        _stmt_stack[-1].append(value_719)
                        value_720 = _Cell("value")
                        _stmt_stack[-1].append(value_720)
                        value_721 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_719, value_720)
                        _stmt_stack[-1].append(value_721)
                        value_722 = _Cell(value_721)
                        _stmt_stack[-1].append(value_722)
                        value_723 = local_t2p_l640_85f8367caa_5.get()
                        _stmt_stack[-1].append(value_723)
                        value_724 = _Cell(value_723)
                        _stmt_stack[-1].append(value_724)
                        value_725 = _Cell("value")
                        _stmt_stack[-1].append(value_725)
                        value_726 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_724, value_725)
                        _stmt_stack[-1].append(value_726)
                        value_727 = _Cell(value_726)
                        _stmt_stack[-1].append(value_727)
                        value_728 = _roots.keep(_Vector([value_722, value_727], 2))
                        local_t2p_l711_e6ca9a797e_728 = _roots.bind(_Cell(value_728))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_730 = _roots.keep(local_t2p_l711_e6ca9a797e_728)
                    value_731 = value_730
                value_732 = _Cell(value_731)
                _stmt_stack[-1].append(value_732)
                value_733 = _Cell("mergeValues")
                _stmt_stack[-1].append(value_733)
                value_734 = _Cell(True)
                _stmt_stack[-1].append(value_734)
                value_735 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_715, value_717, value_732, value_733, value_734)
                _stmt_stack[-1].append(value_735)
                value_736 = _Cell(value_735)
                _stmt_stack[-1].append(value_736)
                value_737 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_704, value_736)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_738 = local_t2p_l646_9f9576e58c_29
                value_739 = _Cell(value_738)
                _stmt_stack[-1].append(value_739)
                value_740 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_739)
                _stmt_stack[-1].append(value_740)
                value_741 = _Cell(value_740)
                _stmt_stack[-1].append(value_741)
                value_742 = _Cell("valid")
                _stmt_stack[-1].append(value_742)
                value_743 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_741, value_742)
                _stmt_stack[-1].append(value_743)
                value_744 = _Cell(value_743)
                _stmt_stack[-1].append(value_744)
                value_745 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_744)
                value_746 = not (value_745)
                value_747 = value_746
                value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_747,))
                _stmt_stack[-1].append(value_748)
                value_749 = _Cell(value_748)
                _stmt_stack[-1].append(value_749)
                value_750 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_749)
                if value_750:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_751 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_751)
                                value_752 = _Cell(value_751)
                                _stmt_stack[-1].append(value_752)
                                value_753 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_752)
                                _stmt_stack[-1].append(value_753)
                                local_t2p_l712_bf83713cf2_753 = value_753
                                _roots.scopes[-1].append(local_t2p_l712_bf83713cf2_753)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_755 = local_t2p_l712_bf83713cf2_753
                                value_756 = _Cell(value_755)
                                _stmt_stack[-1].append(value_756)
                                value_757 = "aborted"
                                value_758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_757,))
                                _stmt_stack[-1].append(value_758)
                                value_759 = _Cell(value_758)
                                _stmt_stack[-1].append(value_759)
                                value_760 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_756, value_759)
                                _stmt_stack[-1].append(value_760)
                                local_t2p_l713_5ca124dbfe_760 = value_760
                                _roots.scopes[-1].append(local_t2p_l713_5ca124dbfe_760)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_762 = local_t2p_l712_bf83713cf2_753
                                value_763 = _Cell(value_762)
                                _stmt_stack[-1].append(value_763)
                                value_764 = local_t2p_l713_5ca124dbfe_760
                                value_765 = _Cell(value_764)
                                _stmt_stack[-1].append(value_765)
                                value_766 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_763, value_765)
                                _stmt_stack[-1].append(value_766)
                                local_t2p_l714_8cfc59fefb_766 = value_766
                                _roots.scopes[-1].append(local_t2p_l714_8cfc59fefb_766)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_768 = local_t2p_l714_8cfc59fefb_766
                            value_769 = _Cell(value_768)
                            _stmt_stack[-1].append(value_769)
                            value_770 = local_t2p_l712_bf83713cf2_753
                            value_771 = _Cell(value_770)
                            _stmt_stack[-1].append(value_771)
                            value_772 = local_t2p_l713_5ca124dbfe_760
                            value_773 = _Cell(value_772)
                            _stmt_stack[-1].append(value_773)
                            with _roots.heap.scope_context:
                                try:
                                    value_774 = local_t2p_l638_6444e06f1d_3.get()
                                    value_775 = _Cell(value_774)
                                    value_776 = _Vector([value_775], 1)
                                    local_t2p_l715_cfe8407563_776 = _roots.bind(_Cell(value_776))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_778 = _roots.keep(local_t2p_l715_cfe8407563_776)
                                value_779 = value_778
                            value_780 = _Cell(value_779)
                            _stmt_stack[-1].append(value_780)
                            value_781 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_769, value_771, value_773, value_780)
                            _stmt_stack[-1].append(value_781)
                            value_782 = value_781
                        value_783 = _Cell(value_782)
                        _stmt_stack[-1].append(value_783)
                        value_784 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_783)
                        if value_784:
                            _stmt_stack.append([])
                            try:
                                value_785 = local_t2p_l638_6444e06f1d_3.get()
                                _stmt_stack[-1].append(value_785)
                                raise _Return(value_785)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_786 = _Cell("Error")
                        _stmt_stack[-1].append(value_786)
                        value_787 = _Cell(True)
                        _stmt_stack[-1].append(value_787)
                        value_788 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_786, value_787)
                        _stmt_stack[-1].append(value_788)
                        value_789 = _Cell(value_788)
                        _stmt_stack[-1].append(value_789)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_790 = "Unmergable intersection. Error path: "
                                value_791 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_790,))
                                _stmt_stack[-1].append(value_791)
                                value_792 = _Cell(value_791)
                                _stmt_stack[-1].append(value_792)
                                value_793 = ""
                                value_794 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_793,))
                                _stmt_stack[-1].append(value_794)
                                value_795 = _Cell(value_794)
                                _stmt_stack[-1].append(value_795)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_796 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_796)
                                        value_797 = _Cell(True)
                                        _stmt_stack[-1].append(value_797)
                                        value_798 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_796, value_797)
                                        _stmt_stack[-1].append(value_798)
                                        local_t2p_l716_627dc18c6e_798 = value_798
                                        _roots.scopes[-1].append(local_t2p_l716_627dc18c6e_798)
                                    with _roots.heap.statement_context:
                                        value_800 = local_t2p_l716_627dc18c6e_798
                                        value_801 = _Cell(value_800)
                                        _stmt_stack[-1].append(value_801)
                                        value_802 = "stringify"
                                        value_803 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_802,))
                                        _stmt_stack[-1].append(value_803)
                                        value_804 = _Cell(value_803)
                                        _stmt_stack[-1].append(value_804)
                                        value_805 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_801, value_804)
                                        _stmt_stack[-1].append(value_805)
                                        local_t2p_l717_52e2ccf3b4_805 = value_805
                                        _roots.scopes[-1].append(local_t2p_l717_52e2ccf3b4_805)
                                    with _roots.heap.statement_context:
                                        value_807 = local_t2p_l716_627dc18c6e_798
                                        value_808 = _Cell(value_807)
                                        _stmt_stack[-1].append(value_808)
                                        value_809 = local_t2p_l717_52e2ccf3b4_805
                                        value_810 = _Cell(value_809)
                                        _stmt_stack[-1].append(value_810)
                                        value_811 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_808, value_810)
                                        _stmt_stack[-1].append(value_811)
                                        local_t2p_l718_7619bdef54_811 = value_811
                                        _roots.scopes[-1].append(local_t2p_l718_7619bdef54_811)
                                    value_813 = local_t2p_l718_7619bdef54_811
                                    value_814 = _Cell(value_813)
                                    _stmt_stack[-1].append(value_814)
                                    value_815 = local_t2p_l716_627dc18c6e_798
                                    value_816 = _Cell(value_815)
                                    _stmt_stack[-1].append(value_816)
                                    value_817 = local_t2p_l717_52e2ccf3b4_805
                                    value_818 = _Cell(value_817)
                                    _stmt_stack[-1].append(value_818)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_819 = local_t2p_l646_9f9576e58c_29
                                            value_820 = _Cell(value_819)
                                            _stmt_stack[-1].append(value_820)
                                            value_821 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_820)
                                            _stmt_stack[-1].append(value_821)
                                            value_822 = _Cell(value_821)
                                            _stmt_stack[-1].append(value_822)
                                            value_823 = _Cell("mergeErrorPath")
                                            _stmt_stack[-1].append(value_823)
                                            value_824 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_822, value_823)
                                            _stmt_stack[-1].append(value_824)
                                            value_825 = _Cell(value_824)
                                            _stmt_stack[-1].append(value_825)
                                            value_826 = _roots.keep(_Vector([value_825], 1))
                                            local_t2p_l719_923b901014_826 = _roots.bind(_Cell(value_826))
                                        value_828 = _roots.keep(local_t2p_l719_923b901014_826)
                                        value_829 = value_828
                                    value_830 = _Cell(value_829)
                                    _stmt_stack[-1].append(value_830)
                                    value_831 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_814, value_816, value_818, value_830)
                                    _stmt_stack[-1].append(value_831)
                                    value_832 = value_831
                                value_833 = _Cell(value_832)
                                _stmt_stack[-1].append(value_833)
                                value_834 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_833)
                                _stmt_stack[-1].append(value_834)
                                value_835 = _Cell(value_834)
                                _stmt_stack[-1].append(value_835)
                                value_836 = ""
                                value_837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_836,))
                                _stmt_stack[-1].append(value_837)
                                value_838 = _Cell(value_837)
                                _stmt_stack[-1].append(value_838)
                                value_839 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_835, value_838)
                                _stmt_stack[-1].append(value_839)
                                value_840 = _Cell(value_839)
                                _stmt_stack[-1].append(value_840)
                                value_841 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_795, value_840)
                                _stmt_stack[-1].append(value_841)
                                value_842 = _Cell(value_841)
                                _stmt_stack[-1].append(value_842)
                                value_843 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_792, value_842)
                                _stmt_stack[-1].append(value_843)
                                value_844 = _Cell(value_843)
                                _stmt_stack[-1].append(value_844)
                                value_845 = _roots.keep(_Vector([value_844], 1))
                                local_t2p_l720_5eb1284116_845 = _roots.bind(_Cell(value_845))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_847 = _roots.keep(local_t2p_l720_5eb1284116_845)
                            value_848 = value_847
                        value_849 = _Cell(value_848)
                        _stmt_stack[-1].append(value_849)
                        value_850 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_789, value_849)
                        _stmt_stack[-1].append(value_850)
                        raise _Thrown("_exception_e18b50ad06c684", value_850, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_851 = local_t2p_l638_6444e06f1d_3.get()
                        local_t2p_l721_7cc20d5e03_851 = value_851
                        _roots.scopes[-1].append(local_t2p_l721_7cc20d5e03_851)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_853 = "value"
                        value_854 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_853,))
                        local_t2p_l722_eadf510c11_854 = value_854
                        _roots.scopes[-1].append(local_t2p_l722_eadf510c11_854)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_856 = local_t2p_l646_9f9576e58c_29
                            value_857 = _Cell(value_856)
                            _stmt_stack[-1].append(value_857)
                            value_858 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_857)
                            _stmt_stack[-1].append(value_858)
                            value_859 = _Cell(value_858)
                            _stmt_stack[-1].append(value_859)
                            value_860 = _Cell("data")
                            _stmt_stack[-1].append(value_860)
                            value_861 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_859, value_860)
                            _stmt_stack[-1].append(value_861)
                            local_t2p_l723_b1605f31d7_861 = value_861
                            _roots.scopes[-1].append(local_t2p_l723_b1605f31d7_861)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_863 = local_t2p_l721_7cc20d5e03_851
                            value_864 = _Cell(value_863)
                            _stmt_stack[-1].append(value_864)
                            value_865 = local_t2p_l722_eadf510c11_854
                            value_866 = _Cell(value_865)
                            _stmt_stack[-1].append(value_866)
                            value_867 = local_t2p_l723_b1605f31d7_861
                            value_868 = _Cell(value_867)
                            _stmt_stack[-1].append(value_868)
                            value_869 = _Cell(True)
                            _stmt_stack[-1].append(value_869)
                            value_870 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_864, value_866, value_868, value_869)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_871 = local_t2p_l723_b1605f31d7_861
                        value_872 = value_871
                    value_873 = _roots.keep(value_872)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_874 = local_t2p_l638_6444e06f1d_3.get()
                _stmt_stack[-1].append(value_874)
                raise _Return(value_874)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_875 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_875)
                raise _Return(value_875)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f37c6fc144 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f37c6fc144(state, local_t2p_l724_f6c3da6884_0, local_t2p_l725_4c74794d5e_1, local_t2p_l726_e7c44aaf9c_2, local_t2p_l727_e2574c6b2b_3, local_t2p_l728_caa1846780_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f37c6fc144"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f37c6fc144, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f37c6fc144:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f37c6fc144 = True
    with state._heap.frame(state, (local_t2p_l724_f6c3da6884_0, local_t2p_l725_4c74794d5e_1, local_t2p_l726_e7c44aaf9c_2, local_t2p_l727_e2574c6b2b_3, local_t2p_l728_caa1846780_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("i")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l729_b24802e782_8 = _roots.bind(_Cell(value_8))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l729_b24802e782_8.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l727_e2574c6b2b_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("length")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = 1.0
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l729_b24802e782_8.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l729_b24802e782_8.value = value_25
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_26 = local_t2p_l729_b24802e782_8.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = 0.0
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("Ge")
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_29, value_32, value_33)
                                value_35 = value_34
                                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                                value_39 = value_38
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_39:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_40 = _Cell("omittable")
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(False)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                                        _stmt_stack[-1].append(value_42)
                                        local_t2p_l730_a369769739_42 = value_42
                                        _roots.scopes[-1].append(local_t2p_l730_a369769739_42)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_44 = local_t2p_l730_a369769739_42
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l728_caa1846780_4.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = "optin"
                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_47, value_50)
                                        value_52 = value_51
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_54)
                                        if value_55:
                                            value_57 = local_t2p_l727_e2574c6b2b_3.get()
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = local_t2p_l729_b24802e782_8.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_58, value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = _Cell(value_63)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = _Cell("_zod")
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _Cell(value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell("optin")
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _Cell(value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell("undefined")
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell(True)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_71, value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_70, value_74)
                                            value_76 = not (value_75)
                                            value_77 = value_76
                                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
                                            _stmt_stack[-1].append(value_78)
                                            value_56 = value_78
                                        else:
                                            value_79 = local_t2p_l727_e2574c6b2b_3.get()
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = local_t2p_l729_b24802e782_8.get()
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_80, value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell("_zod")
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_86, value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _Cell("optout")
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = "optional"
                                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_92, value_95)
                                            value_97 = value_96
                                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                                            _stmt_stack[-1].append(value_98)
                                            value_56 = value_98
                                        value_99 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_99)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_101 = local_t2p_l730_a369769739_42
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_104)
                                        value_106 = not (value_105)
                                        value_107 = value_106
                                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_107,))
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_109)
                                        if value_110:
                                            def value_111():
                                                with _roots.heap.statement_context:
                                                    value_112 = local_t2p_l729_b24802e782_8.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = 1.0
                                                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_116,))
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = _Cell(value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_115, value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    _roots.operands[0].append(value_119)
                                                    return (value_119,)
                                            _forwarded = value_111()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_120 = local_t2p_l729_b24802e782_8.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    local_t2p_l729_b24802e782_8.value = value_122
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_123 = local_t2p_l729_b24802e782_8.get()
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = _Cell(value_123)
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell("i")
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_124, value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _Cell(value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_127)
                                            _stmt_stack[-1].append(value_128)
                                            local_t2p_l731_e461b371ea_128 = value_128
                                            _roots.scopes[-1].append(local_t2p_l731_e461b371ea_128)
                                        with _roots.heap.statement_context:
                                            value_130 = local_t2p_l731_e461b371ea_128
                                            value_131 = _Cell(value_130)
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = _Cell(-1.0)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_131, value_132)
                                            _stmt_stack[-1].append(value_133)
                                            local_t2p_l732_e28acc78b3_133 = value_133
                                            _roots.scopes[-1].append(local_t2p_l732_e28acc78b3_133)
                                        with _roots.heap.statement_context:
                                            value_135 = local_t2p_l729_b24802e782_8.get()
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell(value_135)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = local_t2p_l732_e28acc78b3_133
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_136, value_138)
                                        value_140 = local_t2p_l731_e461b371ea_128
                                        value_141 = value_140
                                except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_142 = 0.0
                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_142,))
                _roots.operands[0].append(value_143)
                return value_143
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_144)
                return value_144
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc06de535c = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc06de535c(state, local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3, local_t2p_l754_13cbea76dc_4, local_t2p_l755_ee96717f92_5, local_t2p_l756_af3588b420_6, local_t2p_l757_7ae637eae5_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc06de535c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc06de535c, unit_232313f05355, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc06de535c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc06de535c = True
    with state._heap.frame(state, (local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3, local_t2p_l754_13cbea76dc_4, local_t2p_l755_ee96717f92_5, local_t2p_l756_af3588b420_6, local_t2p_l757_7ae637eae5_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("i")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(True)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l758_dbb6fcd482_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l758_dbb6fcd482_11.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = 0.0
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l758_dbb6fcd482_11.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l758_dbb6fcd482_11.value = value_21
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_22 = local_t2p_l758_dbb6fcd482_11.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l755_ee96717f92_5.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("length")
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("Lt")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_25, value_30, value_31)
                                value_33 = value_32
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                                value_37 = value_36
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_37:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_38 = _Cell("r")
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(False)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                                        _stmt_stack[-1].append(value_40)
                                        local_t2p_l759_cb36c8a1f3_40 = _roots.bind(_Cell(value_40))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_42 = _Cell("isPresent")
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(False)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_42, value_43)
                                        _stmt_stack[-1].append(value_44)
                                        local_t2p_l760_affd952862_44 = _roots.bind(_Cell(value_44))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_46 = local_t2p_l759_cb36c8a1f3_40.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l753_373fe7cb50_3.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = local_t2p_l758_dbb6fcd482_11.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_49, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_55)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_57 = local_t2p_l760_affd952862_44.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l758_dbb6fcd482_11.get()
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = local_t2p_l756_af3588b420_6.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell("length")
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell("Lt")
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_62, value_67, value_68)
                                        value_70 = value_69
                                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_72)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_74():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_75 = local_t2p_l760_affd952862_44.get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = _Cell(value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_78)
                                                    value_80 = not (value_79)
                                                    value_81 = value_80
                                                    value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                                                    _stmt_stack[-1].append(value_82)
                                                    local_t2p_l761_f1fa3d661f_82 = _roots.bind(_Cell(value_82))
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_84 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_84:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_85 = local_t2p_l761_f1fa3d661f_82.get()
                                                                _stmt_stack[-1].append(value_85)
                                                                value_86 = _Cell(value_85)
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_86)
                                                                if value_87:
                                                                    with _roots.heap.statement_context:
                                                                        value_88 = local_t2p_l758_dbb6fcd482_11.get()
                                                                        _stmt_stack[-1].append(value_88)
                                                                        value_89 = _Cell(value_88)
                                                                        _stmt_stack[-1].append(value_89)
                                                                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                                                                        _stmt_stack[-1].append(value_90)
                                                                        value_91 = _Cell(value_90)
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = local_t2p_l757_7ae637eae5_7.get()
                                                                        _stmt_stack[-1].append(value_92)
                                                                        value_93 = _Cell(value_92)
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = _Cell("Ge")
                                                                        _stmt_stack[-1].append(value_94)
                                                                        value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_91, value_93, value_94)
                                                                        value_96 = value_95
                                                                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
                                                                        _stmt_stack[-1].append(value_97)
                                                                        local_t2p_l761_f1fa3d661f_82.value = value_97
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_98 = local_t2p_l761_f1fa3d661f_82.get()
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = _Cell(value_98)
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_99)
                                                                if value_100:
                                                                    with _roots.heap.statement_context:
                                                                        value_101 = local_t2p_l755_ee96717f92_5.get()
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = _Cell(value_101)
                                                                        _stmt_stack[-1].append(value_102)
                                                                        value_103 = local_t2p_l758_dbb6fcd482_11.get()
                                                                        _stmt_stack[-1].append(value_103)
                                                                        value_104 = _Cell(value_103)
                                                                        _stmt_stack[-1].append(value_104)
                                                                        value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                                                                        _stmt_stack[-1].append(value_105)
                                                                        value_106 = _Cell(value_105)
                                                                        _stmt_stack[-1].append(value_106)
                                                                        value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_102, value_106)
                                                                        _stmt_stack[-1].append(value_107)
                                                                        value_108 = _Cell(value_107)
                                                                        _stmt_stack[-1].append(value_108)
                                                                        value_109 = _Cell("_zod")
                                                                        _stmt_stack[-1].append(value_109)
                                                                        value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                                                                        _stmt_stack[-1].append(value_110)
                                                                        value_111 = _Cell(value_110)
                                                                        _stmt_stack[-1].append(value_111)
                                                                        value_112 = _Cell("optin")
                                                                        _stmt_stack[-1].append(value_112)
                                                                        value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_111, value_112)
                                                                        _stmt_stack[-1].append(value_113)
                                                                        value_114 = _Cell(value_113)
                                                                        _stmt_stack[-1].append(value_114)
                                                                        value_115 = "optional"
                                                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                                                        _stmt_stack[-1].append(value_116)
                                                                        value_117 = _Cell(value_116)
                                                                        _stmt_stack[-1].append(value_117)
                                                                        value_118 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_114, value_117)
                                                                        value_119 = value_118
                                                                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_119,))
                                                                        _stmt_stack[-1].append(value_120)
                                                                        local_t2p_l761_f1fa3d661f_82.value = value_120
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
                                                value_121 = local_t2p_l761_f1fa3d661f_82.get()
                                                _stmt_stack[-1].append(value_121)
                                                value_122 = value_121
                                            return value_122
                                        value_123 = _roots.keep(value_74())
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_124)
                                        if value_125:
                                            def value_126():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_127 = local_t2p_l754_13cbea76dc_4.get()
                                                            _stmt_stack[-1].append(value_127)
                                                            value_128 = _Cell(value_127)
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = _Cell("value")
                                                            _stmt_stack[-1].append(value_129)
                                                            value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                                                            _stmt_stack[-1].append(value_130)
                                                            local_t2p_l762_958dc011ef_130 = value_130
                                                            _roots.scopes[-1].append(local_t2p_l762_958dc011ef_130)
                                                        try:
                                                            value_132 = "length"
                                                            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                                            local_t2p_l763_8a8c0ae1d2_133 = value_133
                                                            _roots.scopes[-1].append(local_t2p_l763_8a8c0ae1d2_133)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_135 = local_t2p_l758_dbb6fcd482_11.get()
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _Cell(value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                                                _stmt_stack[-1].append(value_137)
                                                                local_t2p_l764_cc48d4c60a_137 = value_137
                                                                _roots.scopes[-1].append(local_t2p_l764_cc48d4c60a_137)
                                                            with _roots.heap.statement_context:
                                                                value_139 = local_t2p_l762_958dc011ef_130
                                                                value_140 = _Cell(value_139)
                                                                _stmt_stack[-1].append(value_140)
                                                                value_141 = local_t2p_l763_8a8c0ae1d2_133
                                                                value_142 = _Cell(value_141)
                                                                _stmt_stack[-1].append(value_142)
                                                                value_143 = local_t2p_l764_cc48d4c60a_137
                                                                value_144 = _Cell(value_143)
                                                                _stmt_stack[-1].append(value_144)
                                                                value_145 = _Cell(True)
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_140, value_142, value_144, value_145)
                                                            value_147 = local_t2p_l764_cc48d4c60a_137
                                                            value_148 = value_147
                                                        value_149 = _roots.keep(value_148)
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
                                            value_126()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_150 = local_t2p_l759_cb36c8a1f3_40.get()
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _Cell(value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _Cell("issues")
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_153, value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _Cell("length")
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_156, value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_159)
                                        if value_160:
                                            def value_161():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_162 = local_t2p_l760_affd952862_44.get()
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_165)
                                                            value_167 = not (value_166)
                                                            value_168 = value_167
                                                            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_168,))
                                                            _stmt_stack[-1].append(value_169)
                                                            local_t2p_l765_375e29e749_169 = value_169
                                                            _roots.scopes[-1].append(local_t2p_l765_375e29e749_169)
                                                        value_171 = local_t2p_l765_375e29e749_169
                                                        value_172 = _Cell(value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_172)
                                                        if value_173:
                                                            value_175 = local_t2p_l758_dbb6fcd482_11.get()
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = _Cell(value_175)
                                                            _stmt_stack[-1].append(value_176)
                                                            value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = _Cell(value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            value_179 = local_t2p_l757_7ae637eae5_7.get()
                                                            _stmt_stack[-1].append(value_179)
                                                            value_180 = _Cell(value_179)
                                                            _stmt_stack[-1].append(value_180)
                                                            value_181 = _Cell("Ge")
                                                            _stmt_stack[-1].append(value_181)
                                                            value_182 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_178, value_180, value_181)
                                                            value_183 = value_182
                                                            value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_183,))
                                                            _stmt_stack[-1].append(value_184)
                                                            value_174 = value_184
                                                        else:
                                                            value_185 = local_t2p_l765_375e29e749_169
                                                            value_174 = value_185
                                                        value_186 = _roots.keep(value_174)
                                                    value_187 = _Cell(value_186)
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_187)
                                                    if value_188:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_189 = local_t2p_l754_13cbea76dc_4.get()
                                                                    _stmt_stack[-1].append(value_189)
                                                                    value_190 = _Cell(value_189)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = _Cell("value")
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_190, value_191)
                                                                    _stmt_stack[-1].append(value_192)
                                                                    local_t2p_l766_b9767ceb6a_192 = value_192
                                                                    _roots.scopes[-1].append(local_t2p_l766_b9767ceb6a_192)
                                                                try:
                                                                    value_194 = "length"
                                                                    value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
                                                                    local_t2p_l767_4e0b331f2b_195 = value_195
                                                                    _roots.scopes[-1].append(local_t2p_l767_4e0b331f2b_195)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_197 = local_t2p_l758_dbb6fcd482_11.get()
                                                                        _stmt_stack[-1].append(value_197)
                                                                        value_198 = _Cell(value_197)
                                                                        _stmt_stack[-1].append(value_198)
                                                                        value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                                                        _stmt_stack[-1].append(value_199)
                                                                        local_t2p_l768_78a200b398_199 = value_199
                                                                        _roots.scopes[-1].append(local_t2p_l768_78a200b398_199)
                                                                    with _roots.heap.statement_context:
                                                                        value_201 = local_t2p_l766_b9767ceb6a_192
                                                                        value_202 = _Cell(value_201)
                                                                        _stmt_stack[-1].append(value_202)
                                                                        value_203 = local_t2p_l767_4e0b331f2b_195
                                                                        value_204 = _Cell(value_203)
                                                                        _stmt_stack[-1].append(value_204)
                                                                        value_205 = local_t2p_l768_78a200b398_199
                                                                        value_206 = _Cell(value_205)
                                                                        _stmt_stack[-1].append(value_206)
                                                                        value_207 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_207)
                                                                        value_208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_202, value_204, value_206, value_207)
                                                                    value_209 = local_t2p_l768_78a200b398_199
                                                                    value_210 = value_209
                                                                value_211 = _roots.keep(value_210)
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_212 = local_t2p_l754_13cbea76dc_4.get()
                                                            _stmt_stack[-1].append(value_212)
                                                            value_213 = _Cell(value_212)
                                                            _stmt_stack[-1].append(value_213)
                                                            value_214 = _Cell("issues")
                                                            _stmt_stack[-1].append(value_214)
                                                            value_215 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_213, value_214)
                                                            _stmt_stack[-1].append(value_215)
                                                            local_t2p_l769_9461ad846f_215 = value_215
                                                            _roots.scopes[-1].append(local_t2p_l769_9461ad846f_215)
                                                        with _roots.heap.statement_context:
                                                            value_217 = local_t2p_l769_9461ad846f_215
                                                            value_218 = _Cell(value_217)
                                                            _stmt_stack[-1].append(value_218)
                                                            value_219 = "push"
                                                            value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = _Cell(value_220)
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_218, value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            local_t2p_l770_844ab64cac_222 = value_222
                                                            _roots.scopes[-1].append(local_t2p_l770_844ab64cac_222)
                                                        with _roots.heap.statement_context:
                                                            value_224 = local_t2p_l769_9461ad846f_215
                                                            value_225 = _Cell(value_224)
                                                            _stmt_stack[-1].append(value_225)
                                                            value_226 = local_t2p_l770_844ab64cac_222
                                                            value_227 = _Cell(value_226)
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_225, value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            local_t2p_l771_ef86241590_228 = value_228
                                                            _roots.scopes[-1].append(local_t2p_l771_ef86241590_228)
                                                        value_230 = local_t2p_l771_ef86241590_228
                                                        value_231 = _Cell(value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = local_t2p_l769_9461ad846f_215
                                                        value_233 = _Cell(value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = local_t2p_l770_844ab64cac_222
                                                        value_235 = _Cell(value_234)
                                                        _stmt_stack[-1].append(value_235)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_236 = _Vector([], 0)
                                                                local_t2p_l772_01e028b4d2_236 = _roots.bind(_Cell(value_236))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_238 = _roots.keep(local_t2p_l772_01e028b4d2_236)
                                                                value_239 = _Cell(value_238)
                                                                _stmt_stack[-1].append(value_239)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_240 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                        _stmt_stack[-1].append(value_240)
                                                                        value_241 = _Cell(value_240)
                                                                        _stmt_stack[-1].append(value_241)
                                                                        value_242 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_241)
                                                                        _stmt_stack[-1].append(value_242)
                                                                        local_t2p_l773_25a2d54c13_242 = value_242
                                                                        _roots.scopes[-1].append(local_t2p_l773_25a2d54c13_242)
                                                                    with _roots.heap.statement_context:
                                                                        value_244 = local_t2p_l773_25a2d54c13_242
                                                                        value_245 = _Cell(value_244)
                                                                        _stmt_stack[-1].append(value_245)
                                                                        value_246 = "prefixIssues"
                                                                        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                                                                        _stmt_stack[-1].append(value_247)
                                                                        value_248 = _Cell(value_247)
                                                                        _stmt_stack[-1].append(value_248)
                                                                        value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_245, value_248)
                                                                        _stmt_stack[-1].append(value_249)
                                                                        local_t2p_l774_f1bfee5ad1_249 = value_249
                                                                        _roots.scopes[-1].append(local_t2p_l774_f1bfee5ad1_249)
                                                                    with _roots.heap.statement_context:
                                                                        value_251 = local_t2p_l773_25a2d54c13_242
                                                                        value_252 = _Cell(value_251)
                                                                        _stmt_stack[-1].append(value_252)
                                                                        value_253 = local_t2p_l774_f1bfee5ad1_249
                                                                        value_254 = _Cell(value_253)
                                                                        _stmt_stack[-1].append(value_254)
                                                                        value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_252, value_254)
                                                                        _stmt_stack[-1].append(value_255)
                                                                        local_t2p_l775_706758f197_255 = value_255
                                                                        _roots.scopes[-1].append(local_t2p_l775_706758f197_255)
                                                                    value_257 = local_t2p_l775_706758f197_255
                                                                    value_258 = _Cell(value_257)
                                                                    _stmt_stack[-1].append(value_258)
                                                                    value_259 = local_t2p_l773_25a2d54c13_242
                                                                    value_260 = _Cell(value_259)
                                                                    _stmt_stack[-1].append(value_260)
                                                                    value_261 = local_t2p_l774_f1bfee5ad1_249
                                                                    value_262 = _Cell(value_261)
                                                                    _stmt_stack[-1].append(value_262)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_263 = local_t2p_l758_dbb6fcd482_11.get()
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = _Cell(value_263)
                                                                            _stmt_stack[-1].append(value_264)
                                                                            value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264)
                                                                            _stmt_stack[-1].append(value_265)
                                                                            value_266 = _Cell(value_265)
                                                                            _stmt_stack[-1].append(value_266)
                                                                            value_267 = local_t2p_l759_cb36c8a1f3_40.get()
                                                                            _stmt_stack[-1].append(value_267)
                                                                            value_268 = _Cell(value_267)
                                                                            _stmt_stack[-1].append(value_268)
                                                                            value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268)
                                                                            _stmt_stack[-1].append(value_269)
                                                                            value_270 = _Cell(value_269)
                                                                            _stmt_stack[-1].append(value_270)
                                                                            value_271 = _Cell("issues")
                                                                            _stmt_stack[-1].append(value_271)
                                                                            value_272 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_270, value_271)
                                                                            _stmt_stack[-1].append(value_272)
                                                                            value_273 = _Cell(value_272)
                                                                            _stmt_stack[-1].append(value_273)
                                                                            value_274 = _roots.keep(_Vector([value_266, value_273], 2))
                                                                            local_t2p_l776_8a3d472d54_274 = _roots.bind(_Cell(value_274))
                                                                        value_276 = _roots.keep(local_t2p_l776_8a3d472d54_274)
                                                                        value_277 = value_276
                                                                    value_278 = _Cell(value_277)
                                                                    _stmt_stack[-1].append(value_278)
                                                                    value_279 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_258, value_260, value_262, value_278)
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = value_279
                                                                value_281 = _Cell(value_280)
                                                                _stmt_stack[-1].append(value_281)
                                                                value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_239, value_281)
                                                            value_283 = _roots.keep(local_t2p_l772_01e028b4d2_236)
                                                            value_284 = value_283
                                                        value_285 = _Cell(value_284)
                                                        _stmt_stack[-1].append(value_285)
                                                        value_286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_231, value_233, value_235, value_285)
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = value_286
                                            value_161()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_288():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_289 = local_t2p_l754_13cbea76dc_4.get()
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = _Cell(value_289)
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = _Cell("value")
                                                    _stmt_stack[-1].append(value_291)
                                                    value_292 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_290, value_291)
                                                    _stmt_stack[-1].append(value_292)
                                                    local_t2p_l777_73013fae5a_292 = value_292
                                                    _roots.scopes[-1].append(local_t2p_l777_73013fae5a_292)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_294 = local_t2p_l758_dbb6fcd482_11.get()
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = _Cell(value_294)
                                                    _stmt_stack[-1].append(value_295)
                                                    value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295)
                                                    _stmt_stack[-1].append(value_296)
                                                    local_t2p_l778_53aa33fb10_296 = value_296
                                                    _roots.scopes[-1].append(local_t2p_l778_53aa33fb10_296)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                        value_298 = local_t2p_l759_cb36c8a1f3_40.get()
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = _Cell(value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = _Cell(value_300)
                                                        _stmt_stack[-1].append(value_301)
                                                        value_302 = _Cell("value")
                                                        _stmt_stack[-1].append(value_302)
                                                        value_303 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_301, value_302)
                                                        _stmt_stack[-1].append(value_303)
                                                        local_t2p_l779_c8c1da2317_303 = value_303
                                                        _roots.scopes[-1].append(local_t2p_l779_c8c1da2317_303)
                                                    with _roots.heap.statement_context:
                                                        value_305 = local_t2p_l777_73013fae5a_292
                                                        value_306 = _Cell(value_305)
                                                        _stmt_stack[-1].append(value_306)
                                                        value_307 = local_t2p_l778_53aa33fb10_296
                                                        value_308 = _Cell(value_307)
                                                        _stmt_stack[-1].append(value_308)
                                                        value_309 = local_t2p_l779_c8c1da2317_303
                                                        value_310 = _Cell(value_309)
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = _Cell(True)
                                                        _stmt_stack[-1].append(value_311)
                                                        value_312 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_306, value_308, value_310, value_311)
                                                    value_313 = local_t2p_l779_c8c1da2317_303
                                                    value_314 = value_313
                                                value_315 = _roots.keep(value_314)
                                            return value_315
                                        value_316 = _roots.keep(value_288())
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_317 = local_t2p_l758_dbb6fcd482_11.get()
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = _Cell(value_317)
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_318)
                                    _stmt_stack[-1].append(value_319)
                                    local_t2p_l758_dbb6fcd482_11.value = value_319
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_320 = local_t2p_l758_dbb6fcd482_11.get()
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = _Cell(value_320)
                                            _stmt_stack[-1].append(value_321)
                                            value_322 = _Cell("i")
                                            _stmt_stack[-1].append(value_322)
                                            value_323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_321, value_322)
                                            _stmt_stack[-1].append(value_323)
                                            value_324 = _Cell(value_323)
                                            _stmt_stack[-1].append(value_324)
                                            value_325 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_324)
                                            _stmt_stack[-1].append(value_325)
                                            local_t2p_l780_fbfd6948bc_325 = value_325
                                            _roots.scopes[-1].append(local_t2p_l780_fbfd6948bc_325)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_327 = local_t2p_l780_fbfd6948bc_325
                                            value_328 = _Cell(value_327)
                                            _stmt_stack[-1].append(value_328)
                                            value_329 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_329)
                                            value_330 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_328, value_329)
                                            _stmt_stack[-1].append(value_330)
                                            local_t2p_l781_c47e86511d_330 = value_330
                                            _roots.scopes[-1].append(local_t2p_l781_c47e86511d_330)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_332 = local_t2p_l758_dbb6fcd482_11.get()
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = _Cell(value_332)
                                            _stmt_stack[-1].append(value_333)
                                            value_334 = local_t2p_l781_c47e86511d_330
                                            value_335 = _Cell(value_334)
                                            _stmt_stack[-1].append(value_335)
                                            value_336 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_333, value_335)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_337 = local_t2p_l780_fbfd6948bc_325
                                        value_338 = value_337
                                except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_339 = _Cell("i")
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(True)
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_339, value_340)
                        _stmt_stack[-1].append(value_341)
                        local_t2p_l782_9fb05ece17_341 = _roots.bind(_Cell(value_341))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_343 = local_t2p_l782_9fb05ece17_341.get()
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = local_t2p_l754_13cbea76dc_4.get()
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell(value_345)
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell("value")
                        _stmt_stack[-1].append(value_347)
                        value_348 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_346, value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = _Cell("length")
                        _stmt_stack[-1].append(value_350)
                        value_351 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_349, value_350)
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = 1.0
                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_353,))
                        _stmt_stack[-1].append(value_354)
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_352, value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_344, value_357)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_359 = local_t2p_l782_9fb05ece17_341.get()
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_360)
                        _stmt_stack[-1].append(value_361)
                        local_t2p_l782_9fb05ece17_341.value = value_361
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_362 = local_t2p_l782_9fb05ece17_341.get()
                                _stmt_stack[-1].append(value_362)
                                value_363 = _Cell(value_362)
                                _stmt_stack[-1].append(value_363)
                                value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363)
                                _stmt_stack[-1].append(value_364)
                                value_365 = _Cell(value_364)
                                _stmt_stack[-1].append(value_365)
                                value_366 = local_t2p_l756_af3588b420_6.get()
                                _stmt_stack[-1].append(value_366)
                                value_367 = _Cell(value_366)
                                _stmt_stack[-1].append(value_367)
                                value_368 = _Cell("length")
                                _stmt_stack[-1].append(value_368)
                                value_369 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_367, value_368)
                                _stmt_stack[-1].append(value_369)
                                value_370 = _Cell(value_369)
                                _stmt_stack[-1].append(value_370)
                                value_371 = _Cell("Ge")
                                _stmt_stack[-1].append(value_371)
                                value_372 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_365, value_370, value_371)
                                value_373 = value_372
                                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_373,))
                                _stmt_stack[-1].append(value_374)
                                value_375 = _Cell(value_374)
                                _stmt_stack[-1].append(value_375)
                                value_376 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_375)
                                value_377 = value_376
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_377:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_378 = local_t2p_l755_ee96717f92_5.get()
                                            _stmt_stack[-1].append(value_378)
                                            value_379 = _Cell(value_378)
                                            _stmt_stack[-1].append(value_379)
                                            value_380 = local_t2p_l782_9fb05ece17_341.get()
                                            _stmt_stack[-1].append(value_380)
                                            value_381 = _Cell(value_380)
                                            _stmt_stack[-1].append(value_381)
                                            value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381)
                                            _stmt_stack[-1].append(value_382)
                                            value_383 = _Cell(value_382)
                                            _stmt_stack[-1].append(value_383)
                                            value_384 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_379, value_383)
                                            _stmt_stack[-1].append(value_384)
                                            value_385 = _Cell(value_384)
                                            _stmt_stack[-1].append(value_385)
                                            value_386 = _Cell("_zod")
                                            _stmt_stack[-1].append(value_386)
                                            value_387 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_385, value_386)
                                            _stmt_stack[-1].append(value_387)
                                            value_388 = _Cell(value_387)
                                            _stmt_stack[-1].append(value_388)
                                            value_389 = _Cell("optout")
                                            _stmt_stack[-1].append(value_389)
                                            value_390 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_388, value_389)
                                            _stmt_stack[-1].append(value_390)
                                            value_391 = _Cell(value_390)
                                            _stmt_stack[-1].append(value_391)
                                            value_392 = "optional"
                                            value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_392,))
                                            _stmt_stack[-1].append(value_393)
                                            value_394 = _Cell(value_393)
                                            _stmt_stack[-1].append(value_394)
                                            value_395 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_391, value_394)
                                            value_396 = value_395
                                            value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_396,))
                                            _stmt_stack[-1].append(value_397)
                                            local_t2p_l783_2669cbf378_397 = value_397
                                            _roots.scopes[-1].append(local_t2p_l783_2669cbf378_397)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_399 = local_t2p_l783_2669cbf378_397
                                        value_400 = _Cell(value_399)
                                        _stmt_stack[-1].append(value_400)
                                        value_401 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_400)
                                        if value_401:
                                            value_403 = local_t2p_l754_13cbea76dc_4.get()
                                            _stmt_stack[-1].append(value_403)
                                            value_404 = _Cell(value_403)
                                            _stmt_stack[-1].append(value_404)
                                            value_405 = _Cell("value")
                                            _stmt_stack[-1].append(value_405)
                                            value_406 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_404, value_405)
                                            _stmt_stack[-1].append(value_406)
                                            value_407 = _Cell(value_406)
                                            _stmt_stack[-1].append(value_407)
                                            value_408 = local_t2p_l782_9fb05ece17_341.get()
                                            _stmt_stack[-1].append(value_408)
                                            value_409 = _Cell(value_408)
                                            _stmt_stack[-1].append(value_409)
                                            value_410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_409)
                                            _stmt_stack[-1].append(value_410)
                                            value_411 = _Cell(value_410)
                                            _stmt_stack[-1].append(value_411)
                                            value_412 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_407, value_411)
                                            _stmt_stack[-1].append(value_412)
                                            value_413 = _Cell(value_412)
                                            _stmt_stack[-1].append(value_413)
                                            value_414 = _Cell("undefined")
                                            _stmt_stack[-1].append(value_414)
                                            value_415 = _Cell(True)
                                            _stmt_stack[-1].append(value_415)
                                            value_416 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_414, value_415)
                                            _stmt_stack[-1].append(value_416)
                                            value_417 = _Cell(value_416)
                                            _stmt_stack[-1].append(value_417)
                                            value_418 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_413, value_417)
                                            value_419 = value_418
                                            value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_419,))
                                            _stmt_stack[-1].append(value_420)
                                            value_402 = value_420
                                        else:
                                            value_421 = local_t2p_l783_2669cbf378_397
                                            value_402 = value_421
                                        value_422 = _roots.keep(value_402)
                                    value_423 = _Cell(value_422)
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_423)
                                    if value_424:
                                        def value_425():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_426 = local_t2p_l754_13cbea76dc_4.get()
                                                        _stmt_stack[-1].append(value_426)
                                                        value_427 = _Cell(value_426)
                                                        _stmt_stack[-1].append(value_427)
                                                        value_428 = _Cell("value")
                                                        _stmt_stack[-1].append(value_428)
                                                        value_429 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_427, value_428)
                                                        _stmt_stack[-1].append(value_429)
                                                        local_t2p_l784_c1f4f6aa18_429 = value_429
                                                        _roots.scopes[-1].append(local_t2p_l784_c1f4f6aa18_429)
                                                    try:
                                                        value_431 = "length"
                                                        value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                                                        local_t2p_l785_e1d90031cb_432 = value_432
                                                        _roots.scopes[-1].append(local_t2p_l785_e1d90031cb_432)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_434 = local_t2p_l782_9fb05ece17_341.get()
                                                            _stmt_stack[-1].append(value_434)
                                                            value_435 = _Cell(value_434)
                                                            _stmt_stack[-1].append(value_435)
                                                            value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_435)
                                                            _stmt_stack[-1].append(value_436)
                                                            local_t2p_l786_6ad99cade3_436 = value_436
                                                            _roots.scopes[-1].append(local_t2p_l786_6ad99cade3_436)
                                                        with _roots.heap.statement_context:
                                                            value_438 = local_t2p_l784_c1f4f6aa18_429
                                                            value_439 = _Cell(value_438)
                                                            _stmt_stack[-1].append(value_439)
                                                            value_440 = local_t2p_l785_e1d90031cb_432
                                                            value_441 = _Cell(value_440)
                                                            _stmt_stack[-1].append(value_441)
                                                            value_442 = local_t2p_l786_6ad99cade3_436
                                                            value_443 = _Cell(value_442)
                                                            _stmt_stack[-1].append(value_443)
                                                            value_444 = _Cell(True)
                                                            _stmt_stack[-1].append(value_444)
                                                            value_445 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_439, value_441, value_443, value_444)
                                                        value_446 = local_t2p_l786_6ad99cade3_436
                                                        value_447 = value_446
                                                    value_448 = _roots.keep(value_447)
                                        value_425()
                                    else:
                                        def value_449():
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
                                        value_449()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_450 = local_t2p_l782_9fb05ece17_341.get()
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = _Cell(value_450)
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_451)
                                    _stmt_stack[-1].append(value_452)
                                    local_t2p_l782_9fb05ece17_341.value = value_452
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_453 = local_t2p_l782_9fb05ece17_341.get()
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = _Cell(value_453)
                                            _stmt_stack[-1].append(value_454)
                                            value_455 = _Cell("i")
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_454, value_455)
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = _Cell(value_456)
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_457)
                                            _stmt_stack[-1].append(value_458)
                                            local_t2p_l787_046bc2e8f1_458 = value_458
                                            _roots.scopes[-1].append(local_t2p_l787_046bc2e8f1_458)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_460 = local_t2p_l787_046bc2e8f1_458
                                            value_461 = _Cell(value_460)
                                            _stmt_stack[-1].append(value_461)
                                            value_462 = _Cell(-1.0)
                                            _stmt_stack[-1].append(value_462)
                                            value_463 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_461, value_462)
                                            _stmt_stack[-1].append(value_463)
                                            local_t2p_l788_cc7389185a_463 = value_463
                                            _roots.scopes[-1].append(local_t2p_l788_cc7389185a_463)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_465 = local_t2p_l782_9fb05ece17_341.get()
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = _Cell(value_465)
                                            _stmt_stack[-1].append(value_466)
                                            value_467 = local_t2p_l788_cc7389185a_463
                                            value_468 = _Cell(value_467)
                                            _stmt_stack[-1].append(value_468)
                                            value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_466, value_468)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_470 = local_t2p_l787_046bc2e8f1_458
                                        value_471 = value_470
                                except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_472 = local_t2p_l754_13cbea76dc_4.get()
                _roots.operands[0].append(value_472)
                return value_472
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_473)
                return value_473
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0001cdad14 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0001cdad14(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0001cdad14"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0001cdad14, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0001cdad14:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0001cdad14 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab7a0f46dc = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab7a0f46dc(state, local_t2p_l1656_22616d5f26_0, local_t2p_l1657_176301b59b_1, local_t2p_l1658_8720df9d88_2, local_t2p_l1659_bbf23fe095_3, local_t2p_l1660_fd26f1426b_4, local_t2p_l1661_52dbb4c987_5, local_t2p_l1662_2eeae88397_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab7a0f46dc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab7a0f46dc, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab7a0f46dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab7a0f46dc = True
    with state._heap.frame(state, (local_t2p_l1656_22616d5f26_0, local_t2p_l1657_176301b59b_1, local_t2p_l1658_8720df9d88_2, local_t2p_l1659_bbf23fe095_3, local_t2p_l1660_fd26f1426b_4, local_t2p_l1661_52dbb4c987_5, local_t2p_l1662_2eeae88397_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1657_176301b59b_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1662_2eeae88397_6.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1656_22616d5f26_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1658_8720df9d88_2.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_15, value_19, value_21], 3))
                        local_t2p_l1663_6fcafa651f_22 = _roots.bind(_Cell(value_22))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l1663_6fcafa651f_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("runChecks")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_26, value_27, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6dad86574d = False
def fn____npm_cache_packages_e149b34141797f1bdf_6dad86574d(state, local_t2p_l1792_aca0c38372_0, local_t2p_l1793_b2f3ee854f_1, local_t2p_l1794_f965f68674_2, local_t2p_l1795_d9fa071600_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6dad86574d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6dad86574d, unit_31a6101285ef
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6dad86574d:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6dad86574d = True
    with state._heap.frame(state, (local_t2p_l1792_aca0c38372_0, local_t2p_l1793_b2f3ee854f_1, local_t2p_l1794_f965f68674_2, local_t2p_l1795_d9fa071600_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1795_d9fa071600_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1792_aca0c38372_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1793_b2f3ee854f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1794_f965f68674_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_8bc73e7656(state, value_6, value_8, value_10, value_12)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a549eb8e4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_a549eb8e4c(state, local_t2p_l1838_93c4bf17fb_0, local_t2p_l1839_d5e07013e0_1, local_t2p_l1840_519ddbc968_2, local_t2p_l1841_37671b7c6f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a549eb8e4c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a549eb8e4c, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a549eb8e4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a549eb8e4c = True
    with state._heap.frame(state, (local_t2p_l1838_93c4bf17fb_0, local_t2p_l1839_d5e07013e0_1, local_t2p_l1840_519ddbc968_2, local_t2p_l1841_37671b7c6f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1841_37671b7c6f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1838_93c4bf17fb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1839_d5e07013e0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1841_37671b7c6f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1841_37671b7c6f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_6df147115d(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f5f00a8b34 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f5f00a8b34(state, local_t2p_l1866_e0aae943ee_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f5f00a8b34"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5f00a8b34, unit_31bab27ef392, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5f00a8b34:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5f00a8b34 = True
    with state._heap.frame(state, (local_t2p_l1866_e0aae943ee_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1866_e0aae943ee_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l1866_e0aae943ee_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:5592:5596:parameterInput")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1866_e0aae943ee_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_ebf469f04d(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_ebf469f04d, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_ebf469f04d), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b8f0cfe132 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b8f0cfe132(state, local_t2p_l1889_15e4a43fb1_0, local_t2p_l1890_ed09ee3299_1, local_t2p_l1891_a5f4bf42ff_2, local_t2p_l1892_7e834fefd5_3, local_t2p_l1893_8b144a1ce0_4, local_t2p_l1894_2c10ac8920_5, local_t2p_l1895_7046e2934f_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b8f0cfe132"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8f0cfe132, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8f0cfe132:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8f0cfe132 = True
    with state._heap.frame(state, (local_t2p_l1889_15e4a43fb1_0, local_t2p_l1890_ed09ee3299_1, local_t2p_l1891_a5f4bf42ff_2, local_t2p_l1892_7e834fefd5_3, local_t2p_l1893_8b144a1ce0_4, local_t2p_l1894_2c10ac8920_5, local_t2p_l1895_7046e2934f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l1890_ed09ee3299_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("coerce")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_16 = local_t2p_l1894_2c10ac8920_5.get()
                                            local_t2p_l1896_d8e19aa529_16 = _roots.bind(_Cell(value_16))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_18 = "value"
                                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                                            local_t2p_l1897_b3d2fb176d_19 = _roots.bind(_Cell(value_19))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_21():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_22 = _Cell("String")
                                                    _stmt_stack[-1].append(value_22)
                                                    value_23 = _Cell(True)
                                                    _stmt_stack[-1].append(value_23)
                                                    value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_22, value_23)
                                                    _stmt_stack[-1].append(value_24)
                                                    value_25 = _Cell(value_24)
                                                    _stmt_stack[-1].append(value_25)
                                                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = _Cell(value_26)
                                                    _stmt_stack[-1].append(value_27)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_28 = local_t2p_l1894_2c10ac8920_5.get()
                                                            _stmt_stack[-1].append(value_28)
                                                            value_29 = _Cell(value_28)
                                                            _stmt_stack[-1].append(value_29)
                                                            value_30 = _Cell("value")
                                                            _stmt_stack[-1].append(value_30)
                                                            value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                                                            _stmt_stack[-1].append(value_31)
                                                            value_32 = _Cell(value_31)
                                                            _stmt_stack[-1].append(value_32)
                                                            value_33 = _roots.keep(_Vector([value_32], 1))
                                                            local_t2p_l1898_567562dcd4_33 = _roots.bind(_Cell(value_33))
                                                        value_35 = _roots.keep(local_t2p_l1898_567562dcd4_33)
                                                        value_36 = value_35
                                                    value_37 = _Cell(value_36)
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = _Cell("String")
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = _Cell(True)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_37, value_38, value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    local_t2p_l1899_e0223ac5aa_40 = value_40
                                                    _roots.scopes[-1].append(local_t2p_l1899_e0223ac5aa_40)
                                                _stmt_stack.append([])
                                                try:
                                                    value_42 = local_t2p_l1896_d8e19aa529_16.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = _Cell(value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = local_t2p_l1897_b3d2fb176d_19.get()
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = local_t2p_l1899_e0223ac5aa_40
                                                    value_47 = _Cell(value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = _Cell(True)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_43, value_45, value_47, value_48)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_50 = local_t2p_l1899_e0223ac5aa_40
                                                value_51 = value_50
                                            return value_51
                                        value_52 = _roots.keep(value_21())
                                        value_53 = value_52
                            except _Thrown as value_15:
                                if value_15.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1900_6b9eb2f883_53 = _roots.bind(_Cell(value_15.value))
                                else:
                                    raise
                        except BaseException as value_15:
                            value_14 = value_15
                        if not isinstance(value_14, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_14):
                                    pass
                            except BaseException as value_15:
                                value_14 = value_15
                        if value_14 is not None:
                            raise value_14
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l1894_2c10ac8920_5.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("value")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_59)
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = "string"
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_63, value_66)
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l1894_2c10ac8920_5.get()
                        _stmt_stack[-1].append(value_72)
                        raise _Return(value_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l1894_2c10ac8920_5.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("issues")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l1901_1e9e4abafe_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l1901_1e9e4abafe_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l1901_1e9e4abafe_76
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = "push"
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_79, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l1902_d8903ce474_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l1902_d8903ce474_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l1901_1e9e4abafe_76
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l1902_d8903ce474_83
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_86, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l1903_468bfb5cb5_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l1903_468bfb5cb5_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = local_t2p_l1903_468bfb5cb5_89
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l1901_1e9e4abafe_76
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = local_t2p_l1902_d8903ce474_83
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_97)
                                    local_t2p_l1904_b6d0284e8d_97 = value_97
                                    _roots.scopes[-1].append(local_t2p_l1904_b6d0284e8d_97)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l1904_b6d0284e8d_97
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell("expected")
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = "string"
                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_100, value_101, value_104)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l1904_b6d0284e8d_97
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("code")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = "invalid_type"
                                    value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_107, value_108, value_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_113 = local_t2p_l1904_b6d0284e8d_97
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell("input")
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l1894_2c10ac8920_5.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("value")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_114, value_115, value_120)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l1904_b6d0284e8d_97
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell("inst")
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l1889_15e4a43fb1_0.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_123, value_124, value_126)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_128 = local_t2p_l1904_b6d0284e8d_97
                                value_129 = value_128
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _roots.keep(_Vector([value_130], 1))
                            local_t2p_l1905_5545156cf8_131 = _roots.bind(_Cell(value_131))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_133 = _roots.keep(local_t2p_l1905_5545156cf8_131)
                        value_134 = value_133
                    value_135 = _Cell(value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_92, value_94, value_96, value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = value_136
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_138 = local_t2p_l1894_2c10ac8920_5.get()
                _stmt_stack[-1].append(value_138)
                raise _Return(value_138)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_139)
                raise _Return(value_139)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b96fc0c08b = False
def fn____npm_cache_packages_e149b34141797f1bdf_b96fc0c08b(state, local_t2p_l1949_63bca7a4ee_0, local_t2p_l1950_d33c759ad1_1, local_t2p_l1951_7cd0ef6037_2, local_t2p_l1952_f207d3ada9_3, local_t2p_l1953_75368baa4c_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b96fc0c08b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b96fc0c08b, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b96fc0c08b:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b96fc0c08b = True
    with state._heap.frame(state, (local_t2p_l1949_63bca7a4ee_0, local_t2p_l1950_d33c759ad1_1, local_t2p_l1951_7cd0ef6037_2, local_t2p_l1952_f207d3ada9_3, local_t2p_l1953_75368baa4c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1953_75368baa4c_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l1954_9e156839e7_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1954_9e156839e7_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l1954_9e156839e7_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l1954_9e156839e7_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l1953_75368baa4c_4.get()
                                local_t2p_l1955_a305959a88_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l1955_a305959a88_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l1956_42b7cc1990_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l1956_42b7cc1990_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("guid")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l1957_1d4b5b89c9_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l1957_1d4b5b89c9_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l1955_a305959a88_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l1956_42b7cc1990_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l1957_1d4b5b89c9_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l1957_1d4b5b89c9_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l1954_9e156839e7_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l1958_64a041347a_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l1958_64a041347a_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l1958_64a041347a_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l1959_956617fd9c_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l1959_956617fd9c_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1958_64a041347a_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l1959_956617fd9c_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l1960_1baf76544d_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l1960_1baf76544d_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l1960_1baf76544d_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l1958_64a041347a_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l1959_956617fd9c_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l1952_f207d3ada9_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l1953_75368baa4c_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l1961_2b72974e14_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l1961_2b72974e14_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_79)
                return value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e616158c65 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e616158c65(state, local_t2p_l2097_bcef4ff140_0, local_t2p_l2098_c450038df6_1, local_t2p_l2099_6c4d28240f_2, local_t2p_l2100_975617c521_3, local_t2p_l2101_1e0f983156_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e616158c65"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e616158c65, unit_0cc707b6e6a3, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e616158c65:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e616158c65 = True
    with state._heap.frame(state, (local_t2p_l2097_bcef4ff140_0, local_t2p_l2098_c450038df6_1, local_t2p_l2099_6c4d28240f_2, local_t2p_l2100_975617c521_3, local_t2p_l2101_1e0f983156_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2102_2598e014ed_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2102_2598e014ed_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2102_2598e014ed_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2103_5cfb7cc800_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2103_5cfb7cc800_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2102_2598e014ed_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2103_5cfb7cc800_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2104_b1b175acc2_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2104_b1b175acc2_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2104_b1b175acc2_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2102_2598e014ed_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2103_5cfb7cc800_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2100_975617c521_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l2101_1e0f983156_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l2105_801448df85_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2105_801448df85_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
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
                        value_41 = local_t2p_l2100_975617c521_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l2106_051697abad_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l2106_051697abad_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = "check"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l2107_a0cbf44aea_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2107_a0cbf44aea_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = _Cell("")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(1.0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("(payload) => {\n        try {\n            // Trim whitespace from input\n            const trimmed = payload.value.trim();\n            const url = validateURL(trimmed, def);\n            if (url === URL_BAD_FORMAT) {\n                payload.issues.push({\n                    code: \"invalid_format\",\n                    format: \"url\",\n                    note: \"Invalid URL format\",\n                    input: payload.value,\n                    inst,\n                    continue: !def.abort,\n                });\n                return;\n            }\n            if (url === URL_UNPARSEABLE) {\n                payload.issues.push({\n                    code: \"invalid_format\",\n                    format: \"url\",\n                    input: payload.value,\n                    inst,\n                    continue: !def.abort,\n                });\n                return;\n            }\n            if (url === true) {\n                payload.value = stripTabAndNewline(trimmed);\n                return;\n            }\n            if (def.hostname && !urlHostnameOk(url, def.hostname)) {\n                payload.issues.push({\n                    code: \"invalid_format\",\n                    format: \"url\",\n                    note: \"Invalid hostname\",\n                    pattern: def.hostname.source,\n                    input: payload.value,\n                    inst,\n                    continue: !def.abort,\n                });\n            }\n            if (def.protocol && !urlProtocolOk(url, def.protocol)) {\n                payload.issues.push({\n                    code: \"invalid_format\",\n                    format: \"url\",\n                    note: \"Invalid protocol\",\n                    pattern: def.protocol.source,\n                    input: payload.value,\n                    inst,\n                    continue: !def.abort,\n                });\n            }\n            // Set the output value based on normalize flag\n            payload.value = def.normalize ? url.href : stripTabAndNewline(trimmed);\n            return;\n        }\n        catch (_) {\n            payload.issues.push({\n                code: \"invalid_format\",\n                format: \"url\",\n                input: payload.value,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    }")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l2100_975617c521_3.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l2101_1e0f983156_4.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            def value_58(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_59 = capture0.get()
                                    value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                                    value_61 = _Cell(value_60)
                                    value_62 = capture1.get()
                                    value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                                    value_64 = _Cell(value_63)
                                    return value_58(value_61, value_64)
                                return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db), (state, capture0, capture1,))
                            value_65 = _roots.keep(value_58(value_55, value_57))
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_66)
                            _stmt_stack[-1].append(value_67)
                            local_t2p_l2108_9e66f3446d_67 = value_67
                            _roots.scopes[-1].append(local_t2p_l2108_9e66f3446d_67)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l2106_051697abad_44
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l2107_a0cbf44aea_47
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l2108_9e66f3446d_67
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(True)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_70, value_72, value_74, value_75)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_77 = local_t2p_l2108_9e66f3446d_67
                        value_78 = value_77
                    value_79 = _roots.keep(value_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_80)
                return value_80
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2fcdd5054e = False
def fn____npm_cache_packages_e149b34141797f1bdf_2fcdd5054e(state, local_t2p_l2424_712b84b5cb_0, local_t2p_l2425_df8ff3e925_1, local_t2p_l2426_d559016a14_2, local_t2p_l2427_473be28c5c_3, local_t2p_l2428_80b17c7690_4, local_t2p_l2429_f0a598bf9f_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2fcdd5054e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fcdd5054e, unit_232313f05355, unit_267b7e6535c3, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fcdd5054e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fcdd5054e = True
    with state._heap.frame(state, (local_t2p_l2424_712b84b5cb_0, local_t2p_l2425_df8ff3e925_1, local_t2p_l2426_d559016a14_2, local_t2p_l2427_473be28c5c_3, local_t2p_l2428_80b17c7690_4, local_t2p_l2429_f0a598bf9f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:16931")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isValidCIDRv6")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function isValidCIDRv6(value) {\n    const parts = value.split(\"/\");\n    if (parts.length !== 2)\n        return false;\n    const [address, prefix] = parts;\n    if (!prefix)\n        return false;\n    const prefixNum = Number(prefix);\n    if (`${prefixNum}` !== prefix)\n        return false;\n    if (prefixNum < 0 || prefixNum > 128)\n        return false;\n    return isValidIPv6(address);\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_d92750387c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_d92750387c, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_d92750387c), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2429_f0a598bf9f_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("value")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l2430_32489bd4f0_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l2430_32489bd4f0_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("isValidCIDRv6")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_29, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                value_35 = not (value_34)
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                if value_39:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l2429_f0a598bf9f_5.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("issues")
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l2431_5391f508e6_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l2431_5391f508e6_43)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l2431_5391f508e6_43
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = "push"
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                                _stmt_stack[-1].append(value_50)
                                local_t2p_l2432_aefe558300_50 = value_50
                                _roots.scopes[-1].append(local_t2p_l2432_aefe558300_50)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l2431_5391f508e6_43
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l2432_aefe558300_50
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l2433_d9b92b555e_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l2433_d9b92b555e_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = local_t2p_l2433_d9b92b555e_56
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l2431_5391f508e6_43
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l2432_aefe558300_50
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_64)
                                            local_t2p_l2434_8b4f865e85_64 = value_64
                                            _roots.scopes[-1].append(local_t2p_l2434_8b4f865e85_64)
                                        with _roots.heap.statement_context:
                                            value_66 = local_t2p_l2434_8b4f865e85_64
                                            value_67 = _Cell(value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell("code")
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = "invalid_format"
                                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_67, value_68, value_71)
                                        with _roots.heap.statement_context:
                                            value_73 = local_t2p_l2434_8b4f865e85_64
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell("format")
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = "cidrv6"
                                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_74, value_75, value_78)
                                        with _roots.heap.statement_context:
                                            value_80 = local_t2p_l2434_8b4f865e85_64
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell("input")
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = local_t2p_l2429_f0a598bf9f_5.get()
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _Cell("value")
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_81, value_82, value_87)
                                        with _roots.heap.statement_context:
                                            value_89 = local_t2p_l2434_8b4f865e85_64
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell("inst")
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = local_t2p_l2424_712b84b5cb_0.get()
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_90, value_91, value_93)
                                        with _roots.heap.statement_context:
                                            value_95 = local_t2p_l2434_8b4f865e85_64
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell("continue")
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = local_t2p_l2425_df8ff3e925_1.get()
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = _Cell(value_98)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell("abort")
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_99, value_100)
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_102)
                                            value_104 = not (value_103)
                                            value_105 = value_104
                                            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_97, value_107)
                                        value_109 = local_t2p_l2434_8b4f865e85_64
                                        value_110 = value_109
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _roots.keep(_Vector([value_111], 1))
                                    local_t2p_l2435_e2d637ac33_112 = _roots.bind(_Cell(value_112))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_114 = _roots.keep(local_t2p_l2435_e2d637ac33_112)
                                value_115 = value_114
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = value_117
                    except (_Return, _Thrown) as _stmt_error:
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
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_119)
                return value_119
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aeb1784716 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aeb1784716(state, local_t2p_l2442_d1de26613c_0, local_t2p_l2443_fea6db5a37_1, local_t2p_l2444_e63c9e0969_2, local_t2p_l2445_cfae4eb089_3, local_t2p_l2446_64ab0a8afa_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aeb1784716"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aeb1784716, unit_0fd696333616, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b0841f9b1e1, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aeb1784716:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aeb1784716 = True
    with state._heap.frame(state, (local_t2p_l2442_d1de26613c_0, local_t2p_l2443_fea6db5a37_1, local_t2p_l2444_e63c9e0969_2, local_t2p_l2445_cfae4eb089_3, local_t2p_l2446_64ab0a8afa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2446_64ab0a8afa_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2447_a7ea26a893_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2447_a7ea26a893_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2447_a7ea26a893_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2447_a7ea26a893_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2446_64ab0a8afa_4.get()
                                local_t2p_l2448_150f760444_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2448_150f760444_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2449_b8a9244297_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2449_b8a9244297_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("cidrv6")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2450_94a4688321_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2450_94a4688321_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2448_150f760444_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2449_b8a9244297_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2450_94a4688321_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l2450_94a4688321_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2447_a7ea26a893_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2451_e67bed8ef2_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2451_e67bed8ef2_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2451_e67bed8ef2_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2452_101c308f0b_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2452_101c308f0b_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2451_e67bed8ef2_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2452_101c308f0b_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2453_b3eef3dbe4_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2453_b3eef3dbe4_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l2453_b3eef3dbe4_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2451_e67bed8ef2_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2452_101c308f0b_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2445_cfae4eb089_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2446_64ab0a8afa_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2454_9eb3b13c12_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2454_9eb3b13c12_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_79 = local_t2p_l2445_cfae4eb089_3.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("_zod")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l2455_fb9c441385_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l2455_fb9c441385_82)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_84 = "check"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        local_t2p_l2456_4cc45a7726_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l2456_4cc45a7726_85)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = _Cell("")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(1.0)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell("(payload) => {\n        if (!isValidCIDRv6(payload.value)) {\n            payload.issues.push({\n                code: \"invalid_format\",\n                format: \"cidrv6\",\n                input: payload.value,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    }")
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(True)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l2445_cfae4eb089_3.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l2446_64ab0a8afa_4.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            def value_96(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_43510e20fe(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_97 = capture0.get()
                                    value_98 = _storage._copy_e18b50ad06c684(value_97, True)
                                    value_99 = _Cell(value_98)
                                    value_100 = capture1.get()
                                    value_101 = _storage._copy_e18b50ad06c684(value_100, True)
                                    value_102 = _Cell(value_101)
                                    return value_96(value_99, value_102)
                                return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_43510e20fe, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_43510e20fe), (state, capture0, capture1,))
                            value_103 = _roots.keep(value_96(value_93, value_95))
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_87, value_88, value_89, value_90, value_91, value_104)
                            _stmt_stack[-1].append(value_105)
                            local_t2p_l2457_9f6f6f6ea3_105 = value_105
                            _roots.scopes[-1].append(local_t2p_l2457_9f6f6f6ea3_105)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_107 = local_t2p_l2455_fb9c441385_82
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l2456_4cc45a7726_85
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l2457_9f6f6f6ea3_105
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_108, value_110, value_112, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = local_t2p_l2457_9f6f6f6ea3_105
                        value_116 = value_115
                    value_117 = _roots.keep(value_116)
            except (_Return, _Thrown) as _stmt_error:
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
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_118)
                return value_118
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ae0dab25c9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ae0dab25c9(state, local_t2p_l2701_0416e5801a_0, local_t2p_l2702_74a5f46753_1, local_t2p_l2703_35e1611b86_2, local_t2p_l2704_e3d5486f4a_3, local_t2p_l2705_9b2d67f8e4_4, local_t2p_l2706_55f5b296e8_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ae0dab25c9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae0dab25c9, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae0dab25c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae0dab25c9 = True
    with state._heap.frame(state, (local_t2p_l2701_0416e5801a_0, local_t2p_l2702_74a5f46753_1, local_t2p_l2703_35e1611b86_2, local_t2p_l2704_e3d5486f4a_3, local_t2p_l2705_9b2d67f8e4_4, local_t2p_l2706_55f5b296e8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l2702_74a5f46753_1.get()
                        local_t2p_l2707_133509a3b6_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2707_133509a3b6_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l2707_133509a3b6_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "fn"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l2708_7eb380109d_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l2708_7eb380109d_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l2707_133509a3b6_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l2708_7eb380109d_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l2709_eb56a9f3e5_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l2709_eb56a9f3e5_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l2709_eb56a9f3e5_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l2707_133509a3b6_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2708_7eb380109d_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l2706_55f5b296e8_5.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("value")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _roots.keep(_Vector([value_32], 1))
                            local_t2p_l2710_67b7d7cf94_33 = _roots.bind(_Cell(value_33))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l2710_67b7d7cf94_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                if value_41:
                    try:
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_42)
                        return value_42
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
                        value_43 = local_t2p_l2706_55f5b296e8_5.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("issues")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l2711_8a6a3db1e7_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l2711_8a6a3db1e7_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l2711_8a6a3db1e7_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "push"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l2712_173d379e21_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l2712_173d379e21_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l2711_8a6a3db1e7_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l2712_173d379e21_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l2713_4d73d1a0a8_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l2713_4d73d1a0a8_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l2713_4d73d1a0a8_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l2711_8a6a3db1e7_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l2712_173d379e21_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_67)
                                    local_t2p_l2714_5f09b40455_67 = value_67
                                    _roots.scopes[-1].append(local_t2p_l2714_5f09b40455_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l2714_5f09b40455_67
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("code")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = "invalid_format"
                                    value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l2714_5f09b40455_67
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("format")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l2702_74a5f46753_1.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("format")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l2714_5f09b40455_67
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("input")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = local_t2p_l2706_55f5b296e8_5.get()
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell("value")
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l2714_5f09b40455_67
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell("inst")
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l2701_0416e5801a_0.get()
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_95, value_96, value_98)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_100 = local_t2p_l2714_5f09b40455_67
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("continue")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = local_t2p_l2702_74a5f46753_1.get()
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell("abort")
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_104, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_107)
                                    value_109 = not (value_108)
                                    value_110 = value_109
                                    value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_101, value_102, value_112)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_114 = local_t2p_l2714_5f09b40455_67
                                value_115 = value_114
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _roots.keep(_Vector([value_116], 1))
                            local_t2p_l2715_8533fecfc4_117 = _roots.bind(_Cell(value_117))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_119 = _roots.keep(local_t2p_l2715_8533fecfc4_117)
                        value_120 = value_119
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = value_122
            except (_Return, _Thrown) as _stmt_error:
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
                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_124)
                return value_124
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7cd52c72b = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7cd52c72b(state, local_t2p_l2933_9b1cc9eca3_0, local_t2p_l2934_7e0236214c_1, local_t2p_l2935_618f3a027c_2, local_t2p_l2936_ce54a83376_3, local_t2p_l2937_830ad60c4b_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7cd52c72b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7cd52c72b, unit_b2f09dbb9d56, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7cd52c72b:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7cd52c72b = True
    with state._heap.frame(state, (local_t2p_l2933_9b1cc9eca3_0, local_t2p_l2934_7e0236214c_1, local_t2p_l2935_618f3a027c_2, local_t2p_l2936_ce54a83376_3, local_t2p_l2937_830ad60c4b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2933_9b1cc9eca3_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2937_830ad60c4b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2934_7e0236214c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2935_618f3a027c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2937_830ad60c4b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2937_830ad60c4b_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_a2bd36384d(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_159112eb04 = False
def fn____npm_cache_packages_e149b34141797f1bdf_159112eb04(state, local_t2p_l3080_6973538dc5_0, local_t2p_l3081_1a27c7a923_1, local_t2p_l3082_3eefb7a175_2, local_t2p_l3083_336ea40e31_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_159112eb04"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_159112eb04, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_159112eb04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_159112eb04 = True
    with state._heap.frame(state, (local_t2p_l3080_6973538dc5_0, local_t2p_l3081_1a27c7a923_1, local_t2p_l3082_3eefb7a175_2, local_t2p_l3083_336ea40e31_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3083_336ea40e31_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3080_6973538dc5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3081_1a27c7a923_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3083_336ea40e31_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3083_336ea40e31_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_99b5c8046a(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_525eb9d7ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_525eb9d7ec(state, local_t2p_l3116_c5b73a65bf_0, local_t2p_l3117_5fc5e3bfd6_1, local_t2p_l3118_3b84a237d3_2, local_t2p_l3119_29b6ccba9a_3, local_t2p_l3120_f328fcec97_4, local_t2p_l3121_ba47a88579_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_525eb9d7ec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_525eb9d7ec, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_525eb9d7ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_525eb9d7ec = True
    with state._heap.frame(state, (local_t2p_l3116_c5b73a65bf_0, local_t2p_l3117_5fc5e3bfd6_1, local_t2p_l3118_3b84a237d3_2, local_t2p_l3119_29b6ccba9a_3, local_t2p_l3120_f328fcec97_4, local_t2p_l3121_ba47a88579_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("input")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l3122_b8f189c34b_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3122_b8f189c34b_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3122_b8f189c34b_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3120_f328fcec97_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("value")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3122_b8f189c34b_9
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_22)
                value_24 = value_23
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = "undefined"
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_26, value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    try:
                        value_35 = local_t2p_l3120_f328fcec97_4.get()
                        _roots.operands[0].append(value_35)
                        return value_35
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
                        value_36 = local_t2p_l3120_f328fcec97_4.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("issues")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l3123_8779e9e419_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l3123_8779e9e419_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l3123_8779e9e419_39
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = "push"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_42, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l3124_e78ff10980_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l3124_e78ff10980_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l3123_8779e9e419_39
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l3124_e78ff10980_46
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_49, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l3125_a94cffe735_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l3125_a94cffe735_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = local_t2p_l3125_a94cffe735_52
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l3123_8779e9e419_39
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l3124_e78ff10980_46
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_60)
                                    local_t2p_l3126_7f01332f94_60 = value_60
                                    _roots.scopes[-1].append(local_t2p_l3126_7f01332f94_60)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l3126_7f01332f94_60
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("expected")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = "void"
                                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_63, value_64, value_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l3126_7f01332f94_60
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("code")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = "invalid_type"
                                    value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l3126_7f01332f94_60
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("input")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l3122_b8f189c34b_9
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_82)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l3126_7f01332f94_60
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("inst")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l3116_c5b73a65bf_0.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_85, value_86, value_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = local_t2p_l3126_7f01332f94_60
                                value_91 = value_90
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _roots.keep(_Vector([value_92], 1))
                            local_t2p_l3127_07d2b2bf3b_93 = _roots.bind(_Cell(value_93))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_95 = _roots.keep(local_t2p_l3127_07d2b2bf3b_93)
                        value_96 = value_95
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_55, value_57, value_59, value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98
            except (_Return, _Thrown) as _stmt_error:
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
                value_100 = local_t2p_l3120_f328fcec97_4.get()
                _roots.operands[0].append(value_100)
                return value_100
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_101)
                return value_101
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_78c4ed693f = False
def fn____npm_cache_packages_e149b34141797f1bdf_78c4ed693f(state, local_t2p_l3206_86e2320245_0, local_t2p_l3207_a50bf9ca46_1, local_t2p_l3208_8c1ef64650_2, local_t2p_l3209_b4a043f9b4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78c4ed693f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_78c4ed693f, unit_0cc707b6e6a3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_78c4ed693f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_78c4ed693f = True
    with state._heap.frame(state, (local_t2p_l3206_86e2320245_0, local_t2p_l3207_a50bf9ca46_1, local_t2p_l3208_8c1ef64650_2, local_t2p_l3209_b4a043f9b4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3209_b4a043f9b4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3206_86e2320245_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3207_a50bf9ca46_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3209_b4a043f9b4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7232d654b6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7232d654b6(state, local_t2p_l3261_f34926ec41_0, local_t2p_l3262_f0e64142cb_1, local_t2p_l3263_280108fc7f_2, local_t2p_l3264_8a226ad5bb_3, local_t2p_l3265_9f7e57829d_4, local_t2p_l3266_a268427019_5, local_t2p_l3267_09875f257f_6, local_t2p_l3268_acd627d0bb_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7232d654b6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7232d654b6, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7232d654b6:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7232d654b6 = True
    with state._heap.frame(state, (local_t2p_l3261_f34926ec41_0, local_t2p_l3262_f0e64142cb_1, local_t2p_l3263_280108fc7f_2, local_t2p_l3264_8a226ad5bb_3, local_t2p_l3265_9f7e57829d_4, local_t2p_l3266_a268427019_5, local_t2p_l3267_09875f257f_6, local_t2p_l3268_acd627d0bb_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3261_f34926ec41_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3262_f0e64142cb_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3263_280108fc7f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3264_8a226ad5bb_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3268_acd627d0bb_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3265_9f7e57829d_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3266_a268427019_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3268_acd627d0bb_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3268_acd627d0bb_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(1.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_e50db8dc90(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2(state, local_t2p_l3394_baffc59724_0, local_t2p_l3395_8038c18e66_1, local_t2p_l3396_14d7c2dad8_2, local_t2p_l3397_1473bcac19_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2, unit_3d8dc11f01f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2 = True
    with state._heap.frame(state, (local_t2p_l3394_baffc59724_0, local_t2p_l3395_8038c18e66_1, local_t2p_l3396_14d7c2dad8_2, local_t2p_l3397_1473bcac19_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3395_8038c18e66_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3397_1473bcac19_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3394_baffc59724_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3397_1473bcac19_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3397_1473bcac19_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_0f04fb6f6a(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a7e73f40b3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a7e73f40b3(state, local_t2p_l3834_c17f036fa3_0, local_t2p_l3835_f0ac87b23f_1, local_t2p_l3836_7d9bdd5550_2, local_t2p_l3837_a4ca136f03_3, local_t2p_l3838_65d1a4a85a_4, local_t2p_l3839_b13d9719b8_5, local_t2p_l3840_a6c43235c6_6, local_t2p_l3841_36d9ac32e6_7, local_t2p_l3842_f330ca5038_8, local_t2p_l3843_43470a6081_9, local_t2p_l3844_202d9632a3_10, local_t2p_l3845_213399563f_11, local_t2p_l3846_7a872309e4_12, local_t2p_l3847_641b28ce8b_13, local_t2p_l3848_003e90cef7_14, local_t2p_l3849_6c519710f3_15):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a7e73f40b3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7e73f40b3, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7e73f40b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7e73f40b3 = True
    with state._heap.frame(state, (local_t2p_l3834_c17f036fa3_0, local_t2p_l3835_f0ac87b23f_1, local_t2p_l3836_7d9bdd5550_2, local_t2p_l3837_a4ca136f03_3, local_t2p_l3838_65d1a4a85a_4, local_t2p_l3839_b13d9719b8_5, local_t2p_l3840_a6c43235c6_6, local_t2p_l3841_36d9ac32e6_7, local_t2p_l3842_f330ca5038_8, local_t2p_l3843_43470a6081_9, local_t2p_l3844_202d9632a3_10, local_t2p_l3845_213399563f_11, local_t2p_l3846_7a872309e4_12, local_t2p_l3847_641b28ce8b_13, local_t2p_l3848_003e90cef7_14, local_t2p_l3849_6c519710f3_15,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_17 = _Cell("input")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l3850_aa3d3e0563_19 = value_19
                _roots.scopes[-1].append(local_t2p_l3850_aa3d3e0563_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_21 = local_t2p_l3844_202d9632a3_10.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l3851_455b25c2f8_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l3851_455b25c2f8_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l3851_455b25c2f8_23
                    value_26 = value_25.tag
                    value_27 = value_26 == 0
                    value_28 = value_27
                    if not value_27:
                        value_29 = local_t2p_l3851_455b25c2f8_23
                        value_30 = value_29.tag
                        value_31 = value_30 == 1
                        value_28 = value_31
                    if value_28:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l3837_a4ca136f03_3.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell("value")
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l3852_b82dc57332_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l3852_b82dc57332_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l3844_202d9632a3_10.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l3852_b82dc57332_38
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_41, value_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = local_t2p_l3852_b82dc57332_38
                                value_46 = value_45
                            value_47 = _roots.keep(value_46)
                        value_32 = value_47
                    else:
                        value_48 = local_t2p_l3851_455b25c2f8_23
                        value_32 = value_48
                    value_49 = _roots.keep(value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l3850_aa3d3e0563_19
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l3848_003e90cef7_14.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("value")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l3840_a6c43235c6_6.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l3850_aa3d3e0563_19
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _roots.keep(_Vector([value_67], 1))
                        local_t2p_l3853_5291c51fc2_68 = _roots.bind(_Cell(value_68))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l3853_5291c51fc2_68)
                    value_71 = value_70
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("isObject")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(True)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_61, value_63, value_72, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_76)
                value_78 = not (value_77)
                value_79 = value_78
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_81)
                if value_82:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l3848_003e90cef7_14.get()
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell("issues")
                                _stmt_stack[-1].append(value_85)
                                value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                                _stmt_stack[-1].append(value_86)
                                local_t2p_l3854_210158c21c_86 = value_86
                                _roots.scopes[-1].append(local_t2p_l3854_210158c21c_86)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l3854_210158c21c_86
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = "push"
                                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_89, value_92)
                                _stmt_stack[-1].append(value_93)
                                local_t2p_l3855_1a51f03080_93 = value_93
                                _roots.scopes[-1].append(local_t2p_l3855_1a51f03080_93)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l3854_210158c21c_86
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = local_t2p_l3855_1a51f03080_93
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_96, value_98)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l3856_d61eed37bc_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l3856_d61eed37bc_99)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_101 = local_t2p_l3856_d61eed37bc_99
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l3854_210158c21c_86
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l3855_1a51f03080_93
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_107 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_107)
                                            local_t2p_l3857_cee0c1278d_107 = value_107
                                            _roots.scopes[-1].append(local_t2p_l3857_cee0c1278d_107)
                                        with _roots.heap.statement_context:
                                            value_109 = local_t2p_l3857_cee0c1278d_107
                                            value_110 = _Cell(value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell("expected")
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = "object"
                                            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_110, value_111, value_114)
                                        with _roots.heap.statement_context:
                                            value_116 = local_t2p_l3857_cee0c1278d_107
                                            value_117 = _Cell(value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _Cell("code")
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = "invalid_type"
                                            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = _Cell(value_120)
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_117, value_118, value_121)
                                        with _roots.heap.statement_context:
                                            value_123 = local_t2p_l3857_cee0c1278d_107
                                            value_124 = _Cell(value_123)
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell("input")
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = local_t2p_l3850_aa3d3e0563_19
                                            value_127 = _Cell(value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = _Cell(value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_124, value_125, value_129)
                                        with _roots.heap.statement_context:
                                            value_131 = local_t2p_l3857_cee0c1278d_107
                                            value_132 = _Cell(value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = _Cell("inst")
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = local_t2p_l3834_c17f036fa3_0.get()
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_132, value_133, value_135)
                                        value_137 = local_t2p_l3857_cee0c1278d_107
                                        value_138 = value_137
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _roots.keep(_Vector([value_139], 1))
                                    local_t2p_l3858_0abf269fd6_140 = _roots.bind(_Cell(value_140))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_142 = _roots.keep(local_t2p_l3858_0abf269fd6_140)
                                value_143 = value_142
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_102, value_104, value_106, value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = value_145
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_147 = local_t2p_l3848_003e90cef7_14.get()
                        _roots.operands[0].append(value_147)
                        return value_147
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l3841_36d9ac32e6_7.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                        _stmt_stack[-1].append(value_150)
                        local_t2p_l3859_f6d8d74848_150 = _roots.bind(_Cell(value_150))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_152 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_152:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_153 = local_t2p_l3859_f6d8d74848_150.get()
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_154)
                                    if value_155:
                                        def value_156():
                                            _stmt_stack.append([])
                                            try:
                                                value_157 = local_t2p_l3842_f330ca5038_8.get()
                                                _stmt_stack[-1].append(value_157)
                                                value_158 = _Cell(value_157)
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                                                _stmt_stack[-1].append(value_159)
                                                local_t2p_l3859_f6d8d74848_150.value = value_159
                                            except (_Return, _Thrown) as _stmt_error:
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
                                        def value_160():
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
                                        value_160()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_161 = local_t2p_l3859_f6d8d74848_150.get()
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_162)
                                    if value_163:
                                        def value_164():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_165 = local_t2p_l3849_6c519710f3_15.get()
                                                        local_t2p_l3860_fa04b1060c_165 = value_165
                                                        _roots.scopes[-1].append(local_t2p_l3860_fa04b1060c_165)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_167 = local_t2p_l3860_fa04b1060c_165
                                                    value_168 = value_167.tag
                                                    value_169 = value_168 == 0
                                                    value_170 = value_169
                                                    if not value_169:
                                                        value_171 = local_t2p_l3860_fa04b1060c_165
                                                        value_172 = value_171.tag
                                                        value_173 = value_172 == 1
                                                        value_170 = value_173
                                                    if value_170:
                                                        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_175)
                                                        value_174 = value_175
                                                    else:
                                                        value_176 = local_t2p_l3860_fa04b1060c_165
                                                        value_177 = _Cell(value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = _Cell("async")
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_177, value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_174 = value_179
                                                    value_180 = _roots.keep(value_174)
                                                value_181 = _Cell(value_180)
                                                _stmt_stack[-1].append(value_181)
                                                value_182 = False
                                                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_182,))
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = _Cell(value_183)
                                                _stmt_stack[-1].append(value_184)
                                                value_185 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_181, value_184)
                                                value_186 = value_185
                                                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_186,))
                                                _stmt_stack[-1].append(value_187)
                                                local_t2p_l3859_f6d8d74848_150.value = value_187
                                        value_164()
                                    else:
                                        def value_188():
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
                                        value_188()
                                _stmt_stack.append([])
                                try:
                                    value_189 = local_t2p_l3859_f6d8d74848_150.get()
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_190)
                                    if value_191:
                                        def value_192():
                                            _stmt_stack.append([])
                                            try:
                                                value_193 = local_t2p_l3849_6c519710f3_15.get()
                                                _stmt_stack[-1].append(value_193)
                                                value_194 = _Cell(value_193)
                                                _stmt_stack[-1].append(value_194)
                                                value_195 = _Cell("jitless")
                                                _stmt_stack[-1].append(value_195)
                                                value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_194, value_195)
                                                _stmt_stack[-1].append(value_196)
                                                value_197 = _Cell(value_196)
                                                _stmt_stack[-1].append(value_197)
                                                value_198 = True
                                                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_198,))
                                                _stmt_stack[-1].append(value_199)
                                                value_200 = _Cell(value_199)
                                                _stmt_stack[-1].append(value_200)
                                                value_201 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_197, value_200)
                                                value_202 = not (value_201)
                                                value_203 = value_202
                                                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
                                                _stmt_stack[-1].append(value_204)
                                                local_t2p_l3859_f6d8d74848_150.value = value_204
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_192()
                                    else:
                                        def value_205():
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
                                        value_205()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    value_206 = local_t2p_l3859_f6d8d74848_150.get()
                    _stmt_stack[-1].append(value_206)
                    value_207 = value_206
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_208)
                if value_209:
                    with _roots.heap.statement_context:
                        value_210 = local_t2p_l3839_b13d9719b8_5.get()
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_213)
                        value_215 = not (value_214)
                        value_216 = value_215
                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_216,))
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_218)
                        if value_219:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_220 = local_t2p_l3838_65d1a4a85a_4.get()
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = _Cell(value_220)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = _Cell(value_222)
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = _Cell(value_224)
                                            _stmt_stack[-1].append(value_225)
                                            def value_226():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_227 = local_t2p_l3835_f0ac87b23f_1.get()
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = _Cell(value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = _Cell("shape")
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_228, value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = _Cell(value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _roots.keep(_Vector([value_231], 1))
                                                        local_t2p_l3861_92adf6d81c_232 = _roots.bind(_Cell(value_232))
                                                    value_234 = _roots.keep(local_t2p_l3861_92adf6d81c_232)
                                                    value_235 = value_234
                                                return value_235
                                            value_236 = _roots.keep(value_226())
                                            value_237 = _Cell(value_236)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = _Cell("generateFastpass")
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _Cell(True)
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_223, value_225, value_237, value_238, value_239)
                                            _stmt_stack[-1].append(value_240)
                                            local_t2p_l3862_a481ae4b29_240 = value_240
                                            _roots.scopes[-1].append(local_t2p_l3862_a481ae4b29_240)
                                        _stmt_stack.append([])
                                        try:
                                            value_242 = local_t2p_l3839_b13d9719b8_5.get()
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = _Cell(value_242)
                                            _stmt_stack[-1].append(value_243)
                                            value_244 = local_t2p_l3862_a481ae4b29_240
                                            value_245 = _Cell(value_244)
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_243, value_245)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_247 = local_t2p_l3862_a481ae4b29_240
                                        value_248 = value_247
                                    value_249 = _roots.keep(value_248)
                        else:
                            pass
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_250 = local_t2p_l3839_b13d9719b8_5.get()
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_256 = local_t2p_l3848_003e90cef7_14.get()
                                            value_257 = _Cell(value_256)
                                            value_258 = local_t2p_l3849_6c519710f3_15.get()
                                            value_259 = _Cell(value_258)
                                            value_260 = _Vector([value_257, value_259], 2)
                                            local_t2p_l3863_7ccb64ff63_260 = _roots.bind(_Cell(value_260))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_262 = _roots.keep(local_t2p_l3863_7ccb64ff63_260)
                                        value_263 = value_262
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _Cell("fastpass")
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _Cell(True)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_253, value_255, value_264, value_265, value_266)
                                    _stmt_stack[-1].append(value_267)
                                    local_t2p_l3864_a42751628a_267 = value_267
                                    _roots.scopes[-1].append(local_t2p_l3864_a42751628a_267)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_269 = local_t2p_l3864_a42751628a_267
                                    local_t2p_l3848_003e90cef7_14.value = value_269
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_270 = local_t2p_l3864_a42751628a_267
                                value_271 = value_270
                            value_272 = _roots.keep(value_271)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_273 = local_t2p_l3843_43470a6081_9.get()
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell(value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_276)
                        value_278 = not (value_277)
                        value_279 = value_278
                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_279,))
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_281)
                        if value_282:
                            try:
                                value_283 = local_t2p_l3848_003e90cef7_14.get()
                                _roots.operands[0].append(value_283)
                                return value_283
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
                        value_284 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:35906")
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell("handleCatchall")
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(7.0)
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell("function handleCatchall(proms, input, payload, ctx, def, inst, abortEarly) {\n    const unrecognized = [];\n    const keySet = def.keySet;\n    const _catchall = def.catchall._zod;\n    const t = _catchall.def.type;\n    const optin = _catchall.optin;\n    const optout = _catchall.optout;\n    // starts at 0, not the current length: the shape phase already ran and may have aborted\n    let seen = 0;\n    for (const key in input) {\n        if (abortEarly && payload.issues.length !== seen) {\n            if (util.aborted(payload, seen))\n                break;\n            seen = payload.issues.length;\n        }\n        // Must precede the __proto__ branch: a declared key is not unrecognized, even though the shape loop deliberately strips __proto__ from the parsed output.\n        if (keySet.has(key))\n            continue;\n        // Don't copy an undeclared __proto__ into the result; assignment to a plain {} would replace the result prototype. But in strict mode it is still an unknown key, so report it before skipping.\n        if (key === \"__proto__\") {\n            if (t === \"never\")\n                unrecognized.push(key);\n            continue;\n        }\n        if (t === \"never\") {\n            unrecognized.push(key);\n            continue;\n        }\n        const r = _catchall.run({ value: input[key], issues: [] }, ctx);\n        if (r instanceof Promise) {\n            proms.push(r.then((r) => handlePropertyResult(r, payload, key, input, optin, optout)));\n        }\n        else {\n            handlePropertyResult(r, payload, key, input, optin, optout);\n        }\n    }\n    if (unrecognized.length) {\n        payload.issues.push({\n            code: \"unrecognized_keys\",\n            keys: unrecognized,\n            input,\n            inst,\n            // Describes the shape of the input, not the validity of the parsed value, so it never aborts. The parse still fails; the schema's own checks just get to run first, and an enclosing intersection can reconcile the key against a sibling operand.\n            continue: true,\n        });\n    }\n    if (!proms.length)\n        return payload;\n    return Promise.all(proms).then(() => {\n        return payload;\n    });\n}")
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(True)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(True)
                        _stmt_stack[-1].append(value_289)
                        def value_290():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_f1a19e96dd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_290()
                            return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_f1a19e96dd, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_f1a19e96dd), (state, ))
                        value_291 = _roots.keep(value_290())
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_284, value_285, value_286, value_287, value_288, value_289, value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_297 = _Vector([], 0)
                                        local_t2p_l3865_e200b06c18_297 = _roots.bind(_Cell(value_297))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_299 = _roots.keep(local_t2p_l3865_e200b06c18_297)
                                    value_300 = value_299
                                value_301 = _Cell(value_300)
                                _stmt_stack[-1].append(value_301)
                                value_302 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                value_304 = local_t2p_l3850_aa3d3e0563_19
                                value_305 = _Cell(value_304)
                                _stmt_stack[-1].append(value_305)
                                value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = _Cell(value_306)
                                _stmt_stack[-1].append(value_307)
                                value_308 = local_t2p_l3848_003e90cef7_14.get()
                                _stmt_stack[-1].append(value_308)
                                value_309 = _Cell(value_308)
                                _stmt_stack[-1].append(value_309)
                                value_310 = local_t2p_l3849_6c519710f3_15.get()
                                _stmt_stack[-1].append(value_310)
                                value_311 = _Cell(value_310)
                                _stmt_stack[-1].append(value_311)
                                value_312 = local_t2p_l3844_202d9632a3_10.get()
                                _stmt_stack[-1].append(value_312)
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = local_t2p_l3834_c17f036fa3_0.get()
                                _stmt_stack[-1].append(value_316)
                                value_317 = _Cell(value_316)
                                _stmt_stack[-1].append(value_317)
                                with _roots.heap.scope_context:
                                    try:
                                        value_318 = local_t2p_l3849_6c519710f3_15.get()
                                        local_t2p_l3866_5ccf54ee2d_318 = value_318
                                        _roots.scopes[-1].append(local_t2p_l3866_5ccf54ee2d_318)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_320 = local_t2p_l3866_5ccf54ee2d_318
                                    value_321 = value_320.tag
                                    value_322 = value_321 == 0
                                    value_323 = value_322
                                    if not value_322:
                                        value_324 = local_t2p_l3866_5ccf54ee2d_318
                                        value_325 = value_324.tag
                                        value_326 = value_325 == 1
                                        value_323 = value_326
                                    if value_323:
                                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_328)
                                        value_327 = value_328
                                    else:
                                        value_329 = local_t2p_l3866_5ccf54ee2d_318
                                        value_330 = _Cell(value_329)
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = _Cell("abortEarly")
                                        _stmt_stack[-1].append(value_331)
                                        value_332 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_330, value_331)
                                        _stmt_stack[-1].append(value_332)
                                        value_327 = value_332
                                    value_333 = _roots.keep(value_327)
                                value_334 = _Cell(value_333)
                                _stmt_stack[-1].append(value_334)
                                value_335 = True
                                value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_335,))
                                _stmt_stack[-1].append(value_336)
                                value_337 = _Cell(value_336)
                                _stmt_stack[-1].append(value_337)
                                value_338 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_334, value_337)
                                value_339 = value_338
                                value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_339,))
                                _stmt_stack[-1].append(value_340)
                                value_341 = _Cell(value_340)
                                _stmt_stack[-1].append(value_341)
                                value_342 = _roots.keep(_Vector([value_303, value_307, value_309, value_311, value_315, value_317, value_341], 7))
                                local_t2p_l3867_e7565cc0e4_342 = _roots.bind(_Cell(value_342))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_344 = _roots.keep(local_t2p_l3867_e7565cc0e4_342)
                            value_345 = value_344
                        value_346 = _Cell(value_345)
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell("handleCatchall")
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell(True)
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_294, value_296, value_346, value_347, value_348)
                        _stmt_stack[-1].append(value_349)
                        _roots.operands[0].append(value_349)
                        return value_349
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_350 = local_t2p_l3836_7d9bdd5550_2.get()
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = _Cell(value_352)
                _stmt_stack[-1].append(value_353)
                value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell(value_354)
                _stmt_stack[-1].append(value_355)
                with _roots.heap.scope_context:
                    try:
                        value_356 = local_t2p_l3848_003e90cef7_14.get()
                        value_357 = _Cell(value_356)
                        value_358 = local_t2p_l3849_6c519710f3_15.get()
                        value_359 = _Cell(value_358)
                        value_360 = _Vector([value_357, value_359], 2)
                        local_t2p_l3868_c5379fbb25_360 = _roots.bind(_Cell(value_360))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_362 = _roots.keep(local_t2p_l3868_c5379fbb25_360)
                    value_363 = value_362
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = _Cell("superParse")
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell(True)
                _stmt_stack[-1].append(value_366)
                value_367 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_353, value_355, value_364, value_365, value_366)
                _stmt_stack[-1].append(value_367)
                _roots.operands[0].append(value_367)
                return value_367
            except (_Return, _Thrown) as _stmt_error:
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
                value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_368)
                return value_368
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8348621594 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8348621594(state, local_t2p_l3968_2f17905c87_0, local_t2p_l3969_46a3f15e86_1, local_t2p_l3970_61cc114561_2, local_t2p_l3971_c2edeb8537_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8348621594"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8348621594, unit_232313f05355, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8348621594:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8348621594 = True
    with state._heap.frame(state, (local_t2p_l3968_2f17905c87_0, local_t2p_l3969_46a3f15e86_1, local_t2p_l3970_61cc114561_2, local_t2p_l3971_c2edeb8537_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3971_c2edeb8537_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_zod")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("optin")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("undefined")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_16)
                value_18 = not (value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002(state, local_t2p_l4099_55d2254279_0, local_t2p_l4100_d643e3f5d9_1, local_t2p_l4101_1755b4e6e0_2, local_t2p_l4102_783f73f994_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002 = True
    with state._heap.frame(state, (local_t2p_l4099_55d2254279_0, local_t2p_l4100_d643e3f5d9_1, local_t2p_l4101_1755b4e6e0_2, local_t2p_l4102_783f73f994_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4102_783f73f994_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4099_55d2254279_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4100_d643e3f5d9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4102_783f73f994_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_57e5a7cb01(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe(state, local_t2p_l4248_fcc08e2e7b_0, local_t2p_l4249_aa9f1090b6_1, local_t2p_l4250_44b32217f4_2, local_t2p_l4251_6a86f525d6_3, local_t2p_l4252_fea0afc20e_4, local_t2p_l4253_b76cbf9ac1_5, local_t2p_l4254_94a0d22d09_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe, unit_3d8dc11f01f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe = True
    with state._heap.frame(state, (local_t2p_l4248_fcc08e2e7b_0, local_t2p_l4249_aa9f1090b6_1, local_t2p_l4250_44b32217f4_2, local_t2p_l4251_6a86f525d6_3, local_t2p_l4252_fea0afc20e_4, local_t2p_l4253_b76cbf9ac1_5, local_t2p_l4254_94a0d22d09_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4248_fcc08e2e7b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4249_aa9f1090b6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4250_44b32217f4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4254_94a0d22d09_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4251_6a86f525d6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4252_fea0afc20e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4254_94a0d22d09_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_52e37e844c(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c790744ab6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c790744ab6(state, local_t2p_l4989_b29631f5a9_0, local_t2p_l4990_71c915dc7b_1, local_t2p_l4991_f612db7398_2, local_t2p_l4992_a54e8a09a6_3, local_t2p_l4993_c1ea911e88_4, local_t2p_l4994_f9fa0f8469_5, local_t2p_l4995_e2fd13509d_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c790744ab6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c790744ab6, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c790744ab6:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c790744ab6 = True
    with state._heap.frame(state, (local_t2p_l4989_b29631f5a9_0, local_t2p_l4990_71c915dc7b_1, local_t2p_l4991_f612db7398_2, local_t2p_l4992_a54e8a09a6_3, local_t2p_l4993_c1ea911e88_4, local_t2p_l4994_f9fa0f8469_5, local_t2p_l4995_e2fd13509d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4989_b29631f5a9_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4990_71c915dc7b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4991_f612db7398_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4995_e2fd13509d_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4992_a54e8a09a6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4993_c1ea911e88_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4995_e2fd13509d_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_fb384e0a75(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d51355fcdc = False
def fn____npm_cache_packages_e149b34141797f1bdf_d51355fcdc(state, local_t2p_l5437_33e45a3b34_0, local_t2p_l5438_4e9e4f61eb_1, local_t2p_l5439_1dc6849a33_2, local_t2p_l5440_c195c7552d_3, local_t2p_l5441_75a18290ed_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d51355fcdc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d51355fcdc, unit_05c5b9600a1d, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_af5bb352bec5, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d51355fcdc:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d51355fcdc = True
    with state._heap.frame(state, (local_t2p_l5437_33e45a3b34_0, local_t2p_l5438_4e9e4f61eb_1, local_t2p_l5439_1dc6849a33_2, local_t2p_l5440_c195c7552d_3, local_t2p_l5441_75a18290ed_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("memo")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5442_6c87799489_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5442_6c87799489_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l5443_191b47f0f7_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l5443_191b47f0f7_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l5443_191b47f0f7_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "init"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l5444_6ffce4990d_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l5444_6ffce4990d_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l5443_191b47f0f7_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l5444_6ffce4990d_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l5445_558274d95e_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l5445_558274d95e_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l5445_558274d95e_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l5443_191b47f0f7_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l5444_6ffce4990d_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l5440_c195c7552d_3.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l5441_75a18290ed_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l5446_1eb4c98a24_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l5446_1eb4c98a24_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l5442_6c87799489_8
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("globalConfig")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("memoizer")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l5442_6c87799489_8
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l5447_97bca7c699_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l5447_97bca7c699_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l5447_97bca7c699_60
                    value_63 = value_62.tag
                    value_64 = value_63 == 0
                    value_65 = value_64
                    if not value_64:
                        value_66 = local_t2p_l5447_97bca7c699_60
                        value_67 = value_66.tag
                        value_68 = value_67 == 1
                        value_65 = value_68
                    if value_65:
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_70)
                        value_69 = value_70
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_71 = local_t2p_l5447_97bca7c699_60
                                local_t2p_l5448_f498791492_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l5448_f498791492_71)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l5448_f498791492_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = "attach"
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_74, value_77)
                                _stmt_stack[-1].append(value_78)
                                local_t2p_l5449_1726031b55_78 = value_78
                                _roots.scopes[-1].append(local_t2p_l5449_1726031b55_78)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_80 = local_t2p_l5448_f498791492_71
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l5449_1726031b55_78
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_81, value_83)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l5450_680113e721_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l5450_680113e721_84)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_86 = local_t2p_l5450_680113e721_84
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l5448_f498791492_71
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l5449_1726031b55_78
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                try:
                                    value_92 = local_t2p_l5440_c195c7552d_3.get()
                                    value_93 = _Cell(value_92)
                                    value_94 = _Vector([value_93], 1)
                                    local_t2p_l5451_84553ad5b6_94 = _roots.bind(_Cell(value_94))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_96 = _roots.keep(local_t2p_l5451_84553ad5b6_94)
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_87, value_89, value_91, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = value_99
                        value_69 = value_100
                    value_101 = _roots.keep(value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_102 = local_t2p_l5440_c195c7552d_3.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("_zod")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_103, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l5452_0e20634525_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l5452_0e20634525_105)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_107 = "parse"
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                        local_t2p_l5453_9198a008ac_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l5453_9198a008ac_108)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = _Cell("")
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(2.0)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell("(payload, ctx) => {\n        const input = payload.value;\n        if (!(input instanceof Map)) {\n            payload.issues.push({\n                expected: \"map\",\n                code: \"invalid_type\",\n                input,\n                inst,\n            });\n            return payload;\n        }\n        const proms = [];\n        payload.value = memo ? memo.alloc(inst, payload, new Map(), ctx) : new Map();\n        const abortEarly = ctx?.abortEarly;\n        let seen = payload.issues.length;\n        for (const [key, value] of input) {\n            if (abortEarly && payload.issues.length !== seen) {\n                if (util.aborted(payload, seen))\n                    break;\n                seen = payload.issues.length;\n            }\n            const keyResult = def.keyType._zod.run({ value: key, issues: [] }, ctx);\n            const valueResult = def.valueType._zod.run({ value: value, issues: [] }, ctx);\n            if (keyResult instanceof Promise || valueResult instanceof Promise) {\n                proms.push(Promise.all([keyResult, valueResult]).then(([keyResult, valueResult]) => {\n                    handleMapResult(keyResult, valueResult, payload, key, input, inst, ctx);\n                }));\n            }\n            else {\n                handleMapResult(keyResult, valueResult, payload, key, input, inst, ctx);\n            }\n        }\n        if (proms.length)\n            return Promise.all(proms).then(() => payload);\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(False)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(True)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l5440_c195c7552d_3.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l5441_75a18290ed_4.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = local_t2p_l5442_6c87799489_8
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            def value_121(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_8d5c2410f9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_122 = capture0.get()
                                    value_123 = _storage._copy_e18b50ad06c684(value_122, True)
                                    value_124 = _Cell(value_123)
                                    value_125 = capture1.get()
                                    value_126 = _storage._copy_e18b50ad06c684(value_125, True)
                                    value_127 = _Cell(value_126)
                                    value_128 = capture2.get()
                                    value_129 = _Cell(value_128)
                                    return value_121(value_124, value_127, value_129)
                                return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_8d5c2410f9, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_8d5c2410f9), (state, capture0, capture1, capture2,))
                            value_130 = _roots.keep(value_121(value_116, value_118, value_120))
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_110, value_111, value_112, value_113, value_114, value_131)
                            _stmt_stack[-1].append(value_132)
                            local_t2p_l5454_191932f4b1_132 = value_132
                            _roots.scopes[-1].append(local_t2p_l5454_191932f4b1_132)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_134 = local_t2p_l5452_0e20634525_105
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l5453_9198a008ac_108
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l5454_191932f4b1_132
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(True)
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_135, value_137, value_139, value_140)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_142 = local_t2p_l5454_191932f4b1_132
                        value_143 = value_142
                    value_144 = _roots.keep(value_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:30563")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("capSize")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(2.0)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("function capSize(inst, size) {\n    const caps = util.sizeCaps(inst._zod.def.checks);\n    if (!caps.length)\n        return;\n    const cap = Math.min(...caps.map((c) => c[0]));\n    const parse = inst._zod.parse;\n    inst._zod.parse = (payload, ctx) => {\n        const n = size(payload.value);\n        if (n > cap && !ctx?.skipChecks && ctx?.direction !== \"backward\") {\n            for (const [max, ch] of util.sizeCaps(inst._zod.def.checks)) {\n                if (n > max && ch._zod.def.when(payload)) {\n                    const start = payload.issues.length;\n                    ch._zod.check(payload);\n                    // the value is still the raw input, so no later check may read it\n                    payload.issues[start].continue = false;\n                    util.attachSchema(payload.issues, start, inst);\n                    return payload;\n                }\n            }\n        }\n        return parse(payload, ctx);\n    };\n}")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(True)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(True)
                _stmt_stack[-1].append(value_150)
                def value_151():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_151()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2), (state, ))
                value_152 = _roots.keep(value_151())
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_145, value_146, value_147, value_148, value_149, value_150, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l5440_c195c7552d_3.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = state.global____npm_cache_packages_e149b34141797f1bdf_508c9d8de8.get()
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell("mapSize")
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_161, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _roots.keep(_Vector([value_159, value_164], 2))
                        local_t2p_l5455_dc946a4fbb_165 = _roots.bind(_Cell(value_165))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_167 = _roots.keep(local_t2p_l5455_dc946a4fbb_165)
                    value_168 = value_167
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("capSize")
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(True)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_155, value_157, value_169, value_170, value_171)
                _stmt_stack[-1].append(value_172)
            except (_Return, _Thrown) as _stmt_error:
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
                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_173)
                return value_173
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0c53fb5c0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0c53fb5c0(state, local_t2p_l5637_643552ab05_0, local_t2p_l5638_83ba812c51_1, local_t2p_l5639_4531cee5cc_2, local_t2p_l5640_2032d5f849_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0c53fb5c0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0c53fb5c0, unit_31bab27ef392, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0c53fb5c0:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0c53fb5c0 = True
    with state._heap.frame(state, (local_t2p_l5637_643552ab05_0, local_t2p_l5638_83ba812c51_1, local_t2p_l5639_4531cee5cc_2, local_t2p_l5640_2032d5f849_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5640_2032d5f849_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5637_643552ab05_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5638_83ba812c51_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5640_2032d5f849_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_0a61e7a991(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c71155e900 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c71155e900(state, local_t2p_l6179_b0d0bb147e_0, local_t2p_l6180_cb631eba25_1, local_t2p_l6181_e96810e1a3_2, local_t2p_l6182_df633ba02f_3, local_t2p_l6183_db2c3f7764_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c71155e900"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c71155e900, unit_3d8dc11f01f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c71155e900:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c71155e900 = True
    with state._heap.frame(state, (local_t2p_l6179_b0d0bb147e_0, local_t2p_l6180_cb631eba25_1, local_t2p_l6181_e96810e1a3_2, local_t2p_l6182_df633ba02f_3, local_t2p_l6183_db2c3f7764_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6179_b0d0bb147e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6183_db2c3f7764_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6180_cb631eba25_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6181_e96810e1a3_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6183_db2c3f7764_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_b2bbd9d71b(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b62b5f27e = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b62b5f27e(state, local_t2p_l6321_0a36f6874d_0, local_t2p_l6322_7d9e8fd715_1, local_t2p_l6323_25c0f415bd_2, local_t2p_l6324_7a713fdc86_3, local_t2p_l6325_4b63c7fc54_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b62b5f27e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b62b5f27e, unit_2128f912f635, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b62b5f27e:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b62b5f27e = True
    with state._heap.frame(state, (local_t2p_l6321_0a36f6874d_0, local_t2p_l6322_7d9e8fd715_1, local_t2p_l6323_25c0f415bd_2, local_t2p_l6324_7a713fdc86_3, local_t2p_l6325_4b63c7fc54_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6321_0a36f6874d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6325_4b63c7fc54_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6322_7d9e8fd715_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6323_25c0f415bd_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6325_4b63c7fc54_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_7a059f8237(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef0d3445dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef0d3445dd(state, local_t2p_l6401_547c7200b0_0, local_t2p_l6402_c2fd9e9bf7_1, local_t2p_l6403_e4c9eb5b35_2, local_t2p_l6404_a9ebb170b3_3, local_t2p_l6405_03316d618e_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef0d3445dd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef0d3445dd, unit_2128f912f635, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef0d3445dd:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef0d3445dd = True
    with state._heap.frame(state, (local_t2p_l6401_547c7200b0_0, local_t2p_l6402_c2fd9e9bf7_1, local_t2p_l6403_e4c9eb5b35_2, local_t2p_l6404_a9ebb170b3_3, local_t2p_l6405_03316d618e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6401_547c7200b0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6405_03316d618e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6402_c2fd9e9bf7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6403_e4c9eb5b35_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6405_03316d618e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6405_03316d618e_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_fbe9f2b3a3(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2925a8737a = False
def fn____npm_cache_packages_e149b34141797f1bdf_2925a8737a(state, local_t2p_l6444_e25ac3a265_0, local_t2p_l6445_34ffb58eab_1, local_t2p_l6446_aeab2e10d9_2, local_t2p_l6447_ec92b47a82_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2925a8737a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2925a8737a, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2925a8737a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2925a8737a = True
    with state._heap.frame(state, (local_t2p_l6444_e25ac3a265_0, local_t2p_l6445_34ffb58eab_1, local_t2p_l6446_aeab2e10d9_2, local_t2p_l6447_ec92b47a82_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6447_ec92b47a82_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6444_e25ac3a265_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6445_34ffb58eab_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6447_ec92b47a82_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_508efb0e2d(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e1bc6df090 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e1bc6df090(state, local_t2p_l6448_bcc1d6fcd3_0, local_t2p_l6449_df07d7e3f3_1, local_t2p_l6450_434bd544d0_2, local_t2p_l6451_23659a32de_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e1bc6df090"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1bc6df090, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1bc6df090:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1bc6df090 = True
    with state._heap.frame(state, (local_t2p_l6448_bcc1d6fcd3_0, local_t2p_l6449_df07d7e3f3_1, local_t2p_l6450_434bd544d0_2, local_t2p_l6451_23659a32de_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6451_23659a32de_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("optout")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cc3159f5a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cc3159f5a1(state, local_t2p_l6700_e1f23c1dec_0, local_t2p_l6701_b3ea44cd86_1, local_t2p_l6702_e989d83d40_2, local_t2p_l6703_7b0bdbe730_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cc3159f5a1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc3159f5a1, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc3159f5a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc3159f5a1 = True
    with state._heap.frame(state, (local_t2p_l6700_e1f23c1dec_0, local_t2p_l6701_b3ea44cd86_1, local_t2p_l6702_e989d83d40_2, local_t2p_l6703_7b0bdbe730_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6703_7b0bdbe730_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("code")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = "unrecognized_keys"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_9, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d03edbffcc = False
def fn____npm_cache_packages_e149b34141797f1bdf_d03edbffcc(state, local_t2p_l6720_01f38a7cc9_0, local_t2p_l6721_38cfd6ce59_1, local_t2p_l6722_cc4a912116_2, local_t2p_l6723_b7ed796c7f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d03edbffcc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d03edbffcc, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d03edbffcc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d03edbffcc = True
    with state._heap.frame(state, (local_t2p_l6720_01f38a7cc9_0, local_t2p_l6721_38cfd6ce59_1, local_t2p_l6722_cc4a912116_2, local_t2p_l6723_b7ed796c7f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6723_b7ed796c7f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6720_01f38a7cc9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6721_38cfd6ce59_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6723_b7ed796c7f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_f064f8c165(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d626f2b9ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_d626f2b9ab(state, local_t2p_l6764_3a1f07900f_0, local_t2p_l6765_aaa1a3e27d_1, local_t2p_l6766_d26d83382d_2, local_t2p_l6767_a7a73ef31f_3, local_t2p_l6768_5df949002c_4, local_t2p_l6769_604e24fbb3_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d626f2b9ab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d626f2b9ab, unit_31bab27ef392, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d626f2b9ab:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d626f2b9ab = True
    with state._heap.frame(state, (local_t2p_l6764_3a1f07900f_0, local_t2p_l6765_aaa1a3e27d_1, local_t2p_l6766_d26d83382d_2, local_t2p_l6767_a7a73ef31f_3, local_t2p_l6768_5df949002c_4, local_t2p_l6769_604e24fbb3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6764_3a1f07900f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6765_aaa1a3e27d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6769_604e24fbb3_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6766_d26d83382d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6767_a7a73ef31f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6769_604e24fbb3_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_8de1f377ab(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0958bcefdb = False
def fn____npm_cache_packages_e149b34141797f1bdf_0958bcefdb(state, local_t2p_l6839_302f9c3791_0, local_t2p_l6840_d19d45e9ab_1, local_t2p_l6841_6fb87f4140_2, local_t2p_l6842_6a1ce12894_3, local_t2p_l6843_050d438111_4, local_t2p_l6844_c32c7366e1_5, local_t2p_l6845_2aa9ada94a_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0958bcefdb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0958bcefdb, unit_232313f05355, unit_31a6101285ef, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0958bcefdb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0958bcefdb = True
    with state._heap.frame(state, (local_t2p_l6839_302f9c3791_0, local_t2p_l6840_d19d45e9ab_1, local_t2p_l6841_6fb87f4140_2, local_t2p_l6842_6a1ce12894_3, local_t2p_l6843_050d438111_4, local_t2p_l6844_c32c7366e1_5, local_t2p_l6845_2aa9ada94a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:96243")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("handleCodecTxResult")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(4.0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("function handleCodecTxResult(left, value, nextSchema, ctx) {\n    // Check if transform added any issues\n    if (left.issues.length) {\n        left.aborted = true;\n        return left;\n    }\n    return nextSchema._zod.run({ value, issues: left.issues }, ctx);\n}")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_14()
                    return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_8, value_9, value_10, value_11, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l6839_302f9c3791_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l6845_2aa9ada94a_6.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l6840_d19d45e9ab_1.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("out")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l6841_6fb87f4140_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_22, value_24, value_29, value_31], 4))
                        local_t2p_l6846_5f9d776ff1_32 = _roots.bind(_Cell(value_32))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l6846_5f9d776ff1_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("handleCodecTxResult")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_18, value_20, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3222397e64 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3222397e64(state, local_t2p_l6908_2d2cec6172_0, local_t2p_l6909_2826a54cad_1, local_t2p_l6910_c67520a1b4_2, local_t2p_l6911_34a31fb16b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3222397e64"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3222397e64, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3222397e64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3222397e64 = True
    with state._heap.frame(state, (local_t2p_l6908_2d2cec6172_0, local_t2p_l6909_2826a54cad_1, local_t2p_l6910_c67520a1b4_2, local_t2p_l6911_34a31fb16b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l6911_34a31fb16b_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("def")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("innerType")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l6912_2f12276bd6_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l6912_2f12276bd6_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = local_t2p_l6912_2f12276bd6_11
                    value_14 = value_13.tag
                    value_15 = value_14 == 0
                    value_16 = value_15
                    if not value_15:
                        value_17 = local_t2p_l6912_2f12276bd6_11
                        value_18 = value_17.tag
                        value_19 = value_18 == 1
                        value_16 = value_19
                    if value_16:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_21)
                        value_20 = value_21
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l6912_2f12276bd6_11
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell("_zod")
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l6913_c6b5bac291_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l6913_c6b5bac291_25)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = local_t2p_l6913_c6b5bac291_25
                            value_28 = value_27.tag
                            value_29 = value_28 == 0
                            value_30 = value_29
                            if not value_29:
                                value_31 = local_t2p_l6913_c6b5bac291_25
                                value_32 = value_31.tag
                                value_33 = value_32 == 1
                                value_30 = value_33
                            if value_30:
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_35)
                                value_34 = value_35
                            else:
                                value_36 = local_t2p_l6913_c6b5bac291_25
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("optout")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_34 = value_39
                            value_40 = _roots.keep(value_34)
                        value_20 = value_40
                    value_41 = _roots.keep(value_20)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ad3132255 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ad3132255(state, local_t2p_l6979_49ff21c225_0, local_t2p_l6980_4c0f9ec891_1, local_t2p_l6981_cb3f55d5c2_2, local_t2p_l6982_c094f62f19_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ad3132255"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ad3132255, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ad3132255:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ad3132255 = True
    with state._heap.frame(state, (local_t2p_l6979_49ff21c225_0, local_t2p_l6980_4c0f9ec891_1, local_t2p_l6981_cb3f55d5c2_2, local_t2p_l6982_c094f62f19_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6980_4c0f9ec891_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6982_c094f62f19_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6979_49ff21c225_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6982_c094f62f19_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_10d346865b(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0bc708651a = False
def fn____npm_cache_packages_e149b34141797f1bdf_0bc708651a(state, local_t2p_l7101_388cd65f61_0, local_t2p_l7102_27c628d871_1, local_t2p_l7103_b4ea0d9b42_2, local_t2p_l7104_7df9cbe997_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0bc708651a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bc708651a, unit_15117e683c2d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bc708651a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bc708651a = True
    with state._heap.frame(state, (local_t2p_l7101_388cd65f61_0, local_t2p_l7102_27c628d871_1, local_t2p_l7103_b4ea0d9b42_2, local_t2p_l7104_7df9cbe997_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7104_7df9cbe997_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7101_388cd65f61_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7102_27c628d871_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7104_7df9cbe997_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7104_7df9cbe997_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_47c9783854(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_40f7b29daa = False
def fn____npm_cache_packages_e149b34141797f1bdf_40f7b29daa(state, local_t2p_l7161_a0344ed164_0, local_t2p_l7162_bf23abc8d6_1, local_t2p_l7163_fd5d5562c4_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_40f7b29daa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_40f7b29daa, unit_a28d0c353178, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_40f7b29daa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_40f7b29daa = True
    with state._heap.frame(state, (local_t2p_l7161_a0344ed164_0, local_t2p_l7162_bf23abc8d6_1, local_t2p_l7163_fd5d5562c4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7163_fd5d5562c4_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7161_a0344ed164_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7162_bf23abc8d6_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_3f319a9d90(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        return value_10(value_13, value_16)
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_3f319a9d90, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_3f319a9d90), (state, capture0, capture1,))
                value_17 = _roots.keep(value_10(value_7, value_9))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b97559ddc0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b97559ddc0(state, local_t2p_l7199_eb931d9f2b_0, local_t2p_l7200_e5d308daea_1, local_t2p_l7201_1dc634420e_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b97559ddc0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b97559ddc0, unit_0cc707b6e6a3, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b97559ddc0:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b97559ddc0 = True
    with state._heap.frame(state, (local_t2p_l7199_eb931d9f2b_0, local_t2p_l7200_e5d308daea_1, local_t2p_l7201_1dc634420e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7201_1dc634420e_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7199_eb931d9f2b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("_def")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("input")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7201_1dc634420e_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7199_eb931d9f2b_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7200_e5d308daea_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1):
                    def invoke(argument2):
                        return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        return value_21(value_24, value_27)
                    return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd), (state, capture0, capture1,))
                value_28 = _roots.keep(value_21(value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b2fd2ef814 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b2fd2ef814(state, local_t2p_l7286_dc2e2e7bf1_0, local_t2p_l7287_bba289ad9e_1, local_t2p_l7288_0455cc20a2_2, local_t2p_l7289_51163837d7_3, local_t2p_l7290_b962b48705_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b2fd2ef814"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2fd2ef814, unit_3d0c4d3b503e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2fd2ef814:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2fd2ef814 = True
    with state._heap.frame(state, (local_t2p_l7286_dc2e2e7bf1_0, local_t2p_l7287_bba289ad9e_1, local_t2p_l7288_0455cc20a2_2, local_t2p_l7289_51163837d7_3, local_t2p_l7290_b962b48705_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("F")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7291_e1b458a77f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7291_e1b458a77f_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l7291_e1b458a77f_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7286_dc2e2e7bf1_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("constructor")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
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
                value_18 = local_t2p_l7291_e1b458a77f_8
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l7292_43bbb305ee_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l7292_43bbb305ee_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l7292_43bbb305ee_22
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell("type")
                                _stmt_stack[-1].append(value_26)
                                value_27 = "function"
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_25, value_26, value_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l7292_43bbb305ee_22
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("input")
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l7286_dc2e2e7bf1_0.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("_def")
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell("input")
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_32, value_33, value_41)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l7292_43bbb305ee_22
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("output")
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l7290_b962b48705_4.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_44, value_45, value_47)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_49 = local_t2p_l7292_43bbb305ee_22
                            value_50 = value_49
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _roots.keep(_Vector([value_51], 1))
                        local_t2p_l7293_f44740e96b_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = _roots.keep(local_t2p_l7293_f44740e96b_52)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_21, value_56)
                _stmt_stack[-1].append(value_57)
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
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_58)
                return value_58
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_91f77b693b = False
def fn____npm_cache_packages_e149b34141797f1bdf_91f77b693b(state, local_t2p_l7353_28030c9d8f_0, local_t2p_l7354_78ef34dc36_1, local_t2p_l7355_89a8c4a175_2, local_t2p_l7356_ed98d36cca_3, local_t2p_l7357_7b1d235be0_4, local_t2p_l7358_8c89f5b4ba_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91f77b693b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91f77b693b, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91f77b693b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91f77b693b = True
    with state._heap.frame(state, (local_t2p_l7353_28030c9d8f_0, local_t2p_l7354_78ef34dc36_1, local_t2p_l7355_89a8c4a175_2, local_t2p_l7356_ed98d36cca_3, local_t2p_l7357_7b1d235be0_4, local_t2p_l7358_8c89f5b4ba_5,)) as _roots:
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
                                value_7 = _Cell("Promise")
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(True)
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l7359_019423e2f7_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l7359_019423e2f7_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l7359_019423e2f7_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "resolve"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l7360_09eece0748_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l7360_09eece0748_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l7359_019423e2f7_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l7360_09eece0748_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l7361_4333dc095d_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l7361_4333dc095d_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l7361_4333dc095d_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l7359_019423e2f7_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l7360_09eece0748_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l7357_7b1d235be0_4.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("value")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _roots.keep(_Vector([value_34], 1))
                                    local_t2p_l7362_8c78583f23_35 = _roots.bind(_Cell(value_35))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = _roots.keep(local_t2p_l7362_8c78583f23_35)
                                value_38 = value_37
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = value_40
                        local_t2p_l7363_df0aff3299_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l7363_df0aff3299_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l7363_df0aff3299_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = "then"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l7364_933992775a_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l7364_933992775a_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l7363_df0aff3299_41
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l7364_933992775a_48
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l7365_8b8febf27c_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l7365_8b8febf27c_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l7365_8b8febf27c_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l7363_df0aff3299_41
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l7364_933992775a_48
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = _Cell("")
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(1.0)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("(inner) => def.innerType._zod.run({ value: inner, issues: [] }, ctx)")
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(False)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(True)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l7353_28030c9d8f_0.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l7358_8c89f5b4ba_5.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            def value_71(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_2a0bedc619(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_72 = capture0.get()
                                    value_73 = _storage._copy_e18b50ad06c684(value_72, True)
                                    value_74 = _Cell(value_73)
                                    value_75 = capture1.get()
                                    value_76 = _storage._copy_e18b50ad06c684(value_75, True)
                                    value_77 = _Cell(value_76)
                                    return value_71(value_74, value_77)
                                return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_2a0bedc619, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_2a0bedc619), (state, capture0, capture1,))
                            value_78 = _roots.keep(value_71(value_68, value_70))
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_62, value_63, value_64, value_65, value_66, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _roots.keep(_Vector([value_81], 1))
                            local_t2p_l7366_c45425e2f0_82 = _roots.bind(_Cell(value_82))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_84 = _roots.keep(local_t2p_l7366_c45425e2f0_82)
                        value_85 = value_84
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_86)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6(state, local_t2p_l7458_f8ba01c54d_0, local_t2p_l7459_97e8b7cce6_1, local_t2p_l7460_2d0dc16a4d_2, local_t2p_l7461_46f7ee0af7_3, local_t2p_l7462_1ff55dc852_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6 = True
    with state._heap.frame(state, (local_t2p_l7458_f8ba01c54d_0, local_t2p_l7459_97e8b7cce6_1, local_t2p_l7460_2d0dc16a4d_2, local_t2p_l7461_46f7ee0af7_3, local_t2p_l7462_1ff55dc852_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7458_f8ba01c54d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7462_1ff55dc852_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7459_97e8b7cce6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7460_2d0dc16a4d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7462_1ff55dc852_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7462_1ff55dc852_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_27626dfb3f(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_72d40eda80 = False
def fn____npm_cache_packages_e149b34141797f1bdf_72d40eda80(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_72d40eda80"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_72d40eda80, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_72d40eda80:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_72d40eda80 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_55552e1d8c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7195234c5a = False
def fn____npm_cache_packages_e149b34141797f1bdf_7195234c5a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7195234c5a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7195234c5a, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7195234c5a:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7195234c5a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_91d5b7db78.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d139a96d6a = False
def fn____npm_cache_packages_e149b34141797f1bdf_d139a96d6a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d139a96d6a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d139a96d6a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d139a96d6a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d139a96d6a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("arraySize")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04fe9106da = False
def fn____npm_cache_packages_e149b34141797f1bdf_04fe9106da(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04fe9106da"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04fe9106da, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04fe9106da:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04fe9106da = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodDiscriminatedUnion")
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
