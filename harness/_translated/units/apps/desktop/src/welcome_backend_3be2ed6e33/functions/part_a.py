# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_d4f5112405 = False
def fn_welcome_backend_operations_t2p_async_734_d4f5112405(state, local_t2p_l20196_8e5f504228_0, local_t2p_l20197_533b3ca736_1, local_t2p_l20198_1228712feb_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_d4f5112405"
    global _linked_fn_welcome_backend_operations_t2p_async_734_d4f5112405, unit_0dbb823a3b2b, unit_232313f05355, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_d4f5112405:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_4 as unit_0dbb823a3b2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_d4f5112405 = True
    with state._heap.frame(state, (local_t2p_l20196_8e5f504228_0, local_t2p_l20197_533b3ca736_1, local_t2p_l20198_1228712feb_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20198_1228712feb_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:7446:7453:objectPattern")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20198_1228712feb_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_5, value_6, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l20198_1228712feb_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("@t2:async:7446:7453:excludedKeys")
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_6752_c2589d141a(state, value_15, value_16)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l20198_1228712feb_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l20196_8e5f504228_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l20197_533b3ca736_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24(capture0, capture1):
                    def invoke(argument2):
                        return unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_734_411d6e3c02(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        return value_24(value_26, value_28)
                    return _Function(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_734_411d6e3c02, invoke, clone, state._function_code(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_734_411d6e3c02), (state, capture0, capture1,))
                value_29 = _roots.keep(value_24(value_21, value_23))
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_30)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_d9d4e97d27 = False
def fn_welcome_backend_operations_t2p_async_324_d9d4e97d27(state, local_t2p_l20315_95c3e8d517_0, local_t2p_l20316_8afe4226db_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_d9d4e97d27"
    global _linked_fn_welcome_backend_operations_t2p_async_324_d9d4e97d27, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_d9d4e97d27:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_d9d4e97d27 = True
    with state._heap.frame(state, (local_t2p_l20315_95c3e8d517_0, local_t2p_l20316_8afe4226db_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20316_8afe4226db_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l20316_8afe4226db_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_4, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_9d49c4079b = False
def fn_welcome_backend_operations_t2p_async_218_9d49c4079b(state, local_t2p_l20366_a8b081e56a_0, local_t2p_l20367_f19382c3a4_1, local_t2p_l20368_01f0289984_2, local_t2p_l20369_c1f310634f_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_9d49c4079b"
    global _linked_fn_welcome_backend_operations_t2p_async_218_9d49c4079b, unit_a28d0c353178, unit_b25f96b6f6fa
    if not _linked_fn_welcome_backend_operations_t2p_async_218_9d49c4079b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_2 as unit_b25f96b6f6fa
        _linked_fn_welcome_backend_operations_t2p_async_218_9d49c4079b = True
    with state._heap.frame(state, (local_t2p_l20366_a8b081e56a_0, local_t2p_l20367_f19382c3a4_1, local_t2p_l20368_01f0289984_2, local_t2p_l20369_c1f310634f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20369_c1f310634f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("request_2199")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20369_c1f310634f_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_6, value_7, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20369_c1f310634f_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20366_a8b081e56a_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l20367_f19382c3a4_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20368_01f0289984_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_218_cce8351706(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_37f69ecb266d05(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _storage._copy_37f69ecb266d05(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_23(value_26, value_29, value_31)
                    return _Function(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_218_cce8351706, invoke, clone, state._function_code(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_218_cce8351706), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_17, value_20, value_22))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_installOrigin_86c7c615b0 = False
def fn_welcome_backend_operations_installOrigin_86c7c615b0(state, local_t2p_l20491_ba567632a4_0, local_t2p_l20492_3c0348f30f_1, local_t2p_l20493_1cc620926d_2, local_t2p_l20494_22306a1c5d_3) -> None:
    "Generated function: fn_welcome_backend_operations_installOrigin_86c7c615b0"
    global _linked_fn_welcome_backend_operations_installOrigin_86c7c615b0, unit_4d89f1d7a209, unit_51fda80c043a, unit_897e3c84135f, unit_b4c16337623f, unit_e82cb14f5374, unit_fa6768f26563
    if not _linked_fn_welcome_backend_operations_installOrigin_86c7c615b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_7 as unit_b4c16337623f
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_f as unit_e82cb14f5374
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_welcome_backend_operations_installOrigin_86c7c615b0 = True
    with state._heap.frame(state, (local_t2p_l20491_ba567632a4_0, local_t2p_l20492_3c0348f30f_1, local_t2p_l20493_1cc620926d_2, local_t2p_l20494_22306a1c5d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("invoke")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l20495_38dd1e12d2_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l20495_38dd1e12d2_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("invoke")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(2.0)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20492_3c0348f30f_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20493_1cc620926d_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l20494_22306a1c5d_3.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_arr_fc344b3d21(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_37f69ecb266d05(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _storage._copy_37f69ecb266d05(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture2.get()
                        value_29 = _Cell(value_28)
                        return value_21(value_24, value_27, value_29)
                    return _Function(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_arr_fc344b3d21, invoke, clone, state._function_code(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_arr_fc344b3d21), (state, capture0, capture1, capture2,))
                value_30 = _roots.keep(value_21(value_15, value_18, value_20))
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_11, value_12, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_10, value_33)
            with _roots.heap.statement_context:
                value_35 = _Cell("settingsAndReference")
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(False)
                _roots.operands[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_35, value_36)
                _roots.operands[-1].append(value_37)
                local_t2p_l20496_bdc3bc996c_37 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                value_39 = local_t2p_l20496_bdc3bc996c_37.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell("settingsAndReference")
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(0.0)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l20495_38dd1e12d2_7.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                def value_45(capture0):
                    def invoke(argument1, argument2):
                        return unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_arr_744e274501(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        return value_45(value_47)
                    return _Function(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_arr_744e274501, invoke, clone, state._function_code(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_arr_744e274501), (state, capture0,))
                value_48 = _roots.keep(value_45(value_44))
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_41, value_42, value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_40, value_51)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l20491_ba567632a4_0.get()
                _roots.operands[-1].append(value_53)
                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell("save")
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("save")
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(1.0)
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l20495_38dd1e12d2_7.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l20496_bdc3bc996c_37.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                def value_63(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_met_45a8eb099d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        return value_63(value_65, value_67)
                    return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_met_45a8eb099d, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_met_45a8eb099d), (state, capture0, capture1,))
                value_68 = _roots.keep(value_63(value_60, value_62))
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_57, value_58, value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_55, value_56, value_71)
            return None
        except _Return as returned:
            return returned.value
