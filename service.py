from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    elo_rating: int = raw_data.elo_rating
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "username": username,
        "elo_rating": elo_rating,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    elo_rating: int = raw_data.elo_rating
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "elo_rating": elo_rating,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_moves(db: Session, raw_data: schemas.PostMoves):
    game_id: int = raw_data.game_id
    move_number: int = raw_data.move_number
    uci_notation: str = raw_data.uci_notation
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "game_id": game_id,
        "move_number": move_number,
        "uci_notation": uci_notation,
        "created_at_dt": created_at_dt,
    }
    new_moves = models.Moves(**record_to_be_added)
    db.add(new_moves)
    db.commit()
    # db.refresh(new_moves)
    moves_inserted_record = new_moves.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"moves_inserted_record": moves_inserted_record},
    }
    return res


async def delete_moves_id(db: Session, id: int):

    query = db.query(models.Moves)
    query = query.filter(and_(models.Moves.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        moves_deleted = record_to_delete.to_dict()
    else:
        moves_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"moves_deleted": moves_deleted},
    }
    return res


async def get_games_id(db: Session, id: int):

    query = db.query(models.Games)
    query = query.filter(and_(models.Games.id == id))

    games_one = query.first()

    games_one = (
        (games_one.to_dict() if hasattr(games_one, "to_dict") else vars(games_one))
        if games_one
        else games_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_one": games_one},
    }
    return res


async def post_games(db: Session, raw_data: schemas.PostGames):
    player_white_id: int = raw_data.player_white_id
    player_black_id: int = raw_data.player_black_id
    time_control: str = raw_data.time_control
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "time_control": time_control,
        "created_at_dt": created_at_dt,
        "player_black_id": player_black_id,
        "player_white_id": player_white_id,
    }
    new_games = models.Games(**record_to_be_added)
    db.add(new_games)
    db.commit()
    # db.refresh(new_games)
    games_inserted_record = new_games.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_inserted_record": games_inserted_record},
    }
    return res


async def put_games_id(db: Session, raw_data: schemas.PutGamesId):
    id: int = raw_data.id
    player_white_id: int = raw_data.player_white_id
    player_black_id: int = raw_data.player_black_id
    time_control: str = raw_data.time_control
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Games)
    query = query.filter(and_(models.Games.id == id))
    games_edited_record = query.first()

    if games_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "time_control": time_control,
            "created_at_dt": created_at_dt,
            "player_black_id": player_black_id,
            "player_white_id": player_white_id,
        }.items():
            setattr(games_edited_record, key, value)

        db.commit()

        # db.refresh(games_edited_record)

        games_edited_record = (
            games_edited_record.to_dict()
            if hasattr(games_edited_record, "to_dict")
            else vars(games_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_edited_record": games_edited_record},
    }
    return res


async def delete_games_id(db: Session, id: int):

    query = db.query(models.Games)
    query = query.filter(and_(models.Games.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        games_deleted = record_to_delete.to_dict()
    else:
        games_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_deleted": games_deleted},
    }
    return res


async def get_moves(db: Session):

    query = db.query(models.Moves)

    moves_all = query.all()
    moves_all = (
        [new_data.to_dict() for new_data in moves_all] if moves_all else moves_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"moves_all": moves_all},
    }
    return res


async def get_games(db: Session):

    query = db.query(models.Games)

    games_all = query.all()
    games_all = (
        [new_data.to_dict() for new_data in games_all] if games_all else games_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_all": games_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_moves_id(db: Session, id: int):

    query = db.query(models.Moves)
    query = query.filter(and_(models.Moves.id == id))

    moves_one = query.first()

    moves_one = (
        (moves_one.to_dict() if hasattr(moves_one, "to_dict") else vars(moves_one))
        if moves_one
        else moves_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"moves_one": moves_one},
    }
    return res


async def put_moves_id(db: Session, raw_data: schemas.PutMovesId):
    id: int = raw_data.id
    game_id: int = raw_data.game_id
    move_number: int = raw_data.move_number
    uci_notation: str = raw_data.uci_notation
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Moves)
    query = query.filter(and_(models.Moves.id == id))
    moves_edited_record = query.first()

    if moves_edited_record:
        for key, value in {
            "id": id,
            "game_id": game_id,
            "move_number": move_number,
            "uci_notation": uci_notation,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(moves_edited_record, key, value)

        db.commit()

        # db.refresh(moves_edited_record)

        moves_edited_record = (
            moves_edited_record.to_dict()
            if hasattr(moves_edited_record, "to_dict")
            else vars(moves_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"moves_edited_record": moves_edited_record},
    }
    return res
