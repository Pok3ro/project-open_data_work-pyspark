from dataclasses import dataclass, replace
from datetime import date
from typing import Generic, TypeVar, TypeAlias

T=TypeVar("T")
E=TypeVar("E")

@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T

@dataclass(frozen=True)
class Err(Generic[E]):
    err:E

@dataclass(frozen=True)
class Emission():
    sector: str
    gas: str
    county_id: str
    start_date: date
    end_date: date
    quantity: int
    sources_num: int

#Gruparea cu tipul suma intre rezultatele bune | Erorile aparute
Result : TypeAlias = Ok[T] | Err[E]

#clasificarea tipruilor de erori cuprinse in container-ul Err(E)
@dataclass(frozen=True)
class ParseError:
    row: int
    reasons:tuple[str, ...]

#definirea rezultatelor agregarilor si operatiilor -> monoid
@dataclass(frozen=True)
class EmissionTotal():
    records_count: int = 0
    total_quantity: int = 0

#Categorizarea emisiilor dupa gazul eliberat in aer(C02, CH4, CO)
@dataclass(frozen=True)
class AggregationKey():
    country_code:str
    sector:str
    gas:str
    year:int
    month:int

#Definirea perechilor cheie - valoare pentru stocarea rezultatelor

Summary: TypeAlias = tuple[tuple[AggregationKey, EmissionTotal], ...]

#Definirea rezultatelor din operatia de JOIN a seturilor de date pe diferite tipuri de emisii

@dataclass(frozen=True)
class JoinedEmission:
    co2: Emission
    ch4: Emission
    co: Emission