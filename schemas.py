from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    elo_rating: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    elo_rating: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Games(BaseModel):
    player_white_id: Optional[int]=None
    player_black_id: Optional[int]=None
    time_control: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGames(BaseModel):
    player_white_id: Optional[int]=None
    player_black_id: Optional[int]=None
    time_control: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Moves(BaseModel):
    game_id: Optional[int]=None
    move_number: Optional[int]=None
    uci_notation: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMoves(BaseModel):
    game_id: Optional[int]=None
    move_number: Optional[int]=None
    uci_notation: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    elo_rating: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    elo_rating: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMoves(BaseModel):
    game_id: Optional[int]=None
    move_number: Optional[int]=None
    uci_notation: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGames(BaseModel):
    player_white_id: Optional[int]=None
    player_black_id: Optional[int]=None
    time_control: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGamesId(BaseModel):
    id: int = Field(...)
    player_white_id: Optional[int]=None
    player_black_id: Optional[int]=None
    time_control: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMovesId(BaseModel):
    id: int = Field(...)
    game_id: Optional[int]=None
    move_number: Optional[int]=None
    uci_notation: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMovesIdQueryParams(BaseModel):
    """Query parameter validation for delete_moves_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGamesIdQueryParams(BaseModel):
    """Query parameter validation for get_games_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGamesIdQueryParams(BaseModel):
    """Query parameter validation for delete_games_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMovesIdQueryParams(BaseModel):
    """Query parameter validation for get_moves_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
