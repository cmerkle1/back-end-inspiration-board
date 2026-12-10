from app.db import db
from flask import abort, make_response

class Board(db.Model):
    __tablename__ = "board"

    board_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String)
    owner = db.Column(db.String)

    def validate_board(board_id):
        '''Validates a board_id within the
        db. If board doesn't exist, return 404. If board_id
        is invalid, return 400. Else, will return the
        specified board'''
        try:
            board_id = int(board_id)
        except:
            response = {"message": f"board {board_id} invalid"}
            abort(make_response(response, 400))

        query = db.select(Board).where(Board.board_id == board_id)
        board = db.session.scalar(query)

        if not board:
            response = {"message": f"board {board_id} not found."}
            abort(make_response(response, 404))

        return board

# POST
# GET one board
# GET all boards